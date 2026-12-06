# Copyright (c) Microsoft Corporation.
# Licensed under the MIT License.

from .local_sandbox import LocalSandbox, SandboxSession
from .docker_sandbox import DockerSandbox

# Valid values for the --sandbox CLI option / SANDBOX env var.
SANDBOX_OPTIONS = ("local", "docker", "finq")


def create_sandbox(sandbox: str = "local") -> "LocalSandbox | DockerSandbox":
    """Instantiate a sandbox from a config string.

    Parameters
    ----------
    sandbox : str
        ``"local"`` (default), ``"docker"`` or ``"finq"`` (disposable network-less worker;
        needs FINQ_SANDBOX_ADAPTER_DIR and FINQ_SANDBOX_IMAGE, see ``finq_loader``).
    """
    if sandbox == "finq":
        from .finq_loader import create_finq_sandbox
        return create_finq_sandbox()
    if sandbox == "docker":
        return DockerSandbox()
    return LocalSandbox()
