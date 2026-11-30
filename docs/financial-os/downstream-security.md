# Financial OS downstream Python dependency assessment

Assessed on 2026-11-30 against Microsoft upstream 5477f0e236426dc8f74a498ec400414fba7fbc0f.

The original locked Python 3.12 environment reported 72 known vulnerabilities in 17 packages through pip-audit. Refreshing the lock removed all except two LiteLLM findings. The downstream requirement permits patched LiteLLM releases and resolves to 1.111.1 in this lock.

The Microsoft package-feed metadata URL for clickhouse-connect returned HTTP 404 during resolution. The downstream default index is PyPI so the committed lock can be reproduced. The revision retains the upstream MIT licence and copyright notices.

## Verification

- `uv lock --check` passed.
- `uv sync --frozen --python 3.12` passed on macOS arm64.
- pip-audit against the installed site-packages reported no known vulnerabilities. This result covers the assessed Python environment. JavaScript packages and sandbox-image packages require their own audits.
- With the upstream sandbox Dockerfile built locally and DOCKER_SANDBOX_IMAGE set to that image, `python -m pytest tests/backend/auth tests/backend/security -q` passed 492 tests, skipped one and emitted three Flask session deprecation warnings.

This remains synthetic assessment. Shared Financial OS identity, consent, artifact APIs, model-gateway integration, production sandbox policy and Atlas/Wealth acceptance require the OS integration work tracked in finq-atlas PR 274. Cross-platform packaging and full upstream regression coverage remain open.
