# Licensed under the MIT License.
"""The finq sandbox option fails closed and never falls back to a weaker sandbox."""
import pytest

from data_formulator.sandbox import SANDBOX_OPTIONS, create_sandbox
from data_formulator.sandbox.finq_loader import FinqSandboxUnavailable


def test_finq_is_a_listed_option():
    assert "finq" in SANDBOX_OPTIONS


@pytest.mark.parametrize("missing", ["FINQ_SANDBOX_ADAPTER_DIR", "FINQ_SANDBOX_IMAGE"])
def test_missing_config_fails_closed(monkeypatch, tmp_path, missing):
    monkeypatch.setenv("FINQ_SANDBOX_ADAPTER_DIR", str(tmp_path))
    monkeypatch.setenv("FINQ_SANDBOX_IMAGE", "img@sha256:" + "0" * 64)
    monkeypatch.delenv(missing)
    with pytest.raises(FinqSandboxUnavailable):
        create_sandbox("finq")


def test_adapter_dir_without_adapter_fails_closed(monkeypatch, tmp_path):
    monkeypatch.setenv("FINQ_SANDBOX_ADAPTER_DIR", str(tmp_path))
    monkeypatch.setenv("FINQ_SANDBOX_IMAGE", "img@sha256:" + "0" * 64)
    with pytest.raises(FinqSandboxUnavailable):
        create_sandbox("finq")


def test_unknown_name_still_gets_local():
    assert type(create_sandbox("nope")).__name__ == "LocalSandbox"
