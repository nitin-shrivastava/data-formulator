# Licensed under the MIT License.

"""Loader for the optional ``finq`` sandbox (disposable, network-less Docker worker).

The worker, job controller and adapter live in the FinQ Atlas repository
(``platform/financial-os/integrations/data-formulator``). This module only wires them in when
``SANDBOX=finq``; it fails closed with a clear error if anything is missing, and never falls back
to a weaker sandbox.

Configuration (environment variables, no secrets):
  FINQ_SANDBOX_ADAPTER_DIR  directory holding finq_sandbox.py, jobs.py and worker.py
  FINQ_SANDBOX_IMAGE        worker image reference, pinned by digest
  FINQ_SANDBOX_CLIENT_ID    client identity the controller bounds jobs by (default: data-formulator)
"""

import importlib
import os
import sys
import threading

_lock = threading.Lock()
_controller = None


class FinqSandboxUnavailable(RuntimeError):
    """The finq sandbox was requested but is not configured correctly."""


def _required(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise FinqSandboxUnavailable(f"SANDBOX=finq requires {name} to be set.")
    return value


def create_finq_sandbox():
    global _controller
    adapter_dir = os.path.abspath(_required("FINQ_SANDBOX_ADAPTER_DIR"))
    image = _required("FINQ_SANDBOX_IMAGE")
    client_id = os.environ.get("FINQ_SANDBOX_CLIENT_ID", "data-formulator").strip() or "data-formulator"
    if not os.path.isfile(os.path.join(adapter_dir, "finq_sandbox.py")):
        raise FinqSandboxUnavailable("FINQ_SANDBOX_ADAPTER_DIR does not contain finq_sandbox.py.")
    if adapter_dir not in sys.path:
        sys.path.insert(0, adapter_dir)
    try:
        jobs = importlib.import_module("jobs")
        adapter = importlib.import_module("finq_sandbox")
    except ImportError as error:
        raise FinqSandboxUnavailable(f"The finq sandbox adapter could not be imported: {error}") from error
    with _lock:
        if _controller is None:
            # Only the configured client may run; the controller still bounds concurrency, queue and per-client jobs.
            _controller = jobs.JobController(authorize=lambda requested: requested == client_id)
    return adapter.FinqSandbox(_controller, client_id, image)
