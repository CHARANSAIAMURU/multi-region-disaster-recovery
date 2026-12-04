# 12 — Multi-region disaster recovery and incident remediation platform

## Scope
Two in-memory region stores, replication, approved failover and observable lost writes. This is a locally executable engineering reference implementation, **not a production-ready deployment**.

## Architecture
Local: synthetic fixtures → `project.py` orchestration → `core.py` components → JSON and HTML demo.

Target (design only): Regional clusters → replicated database → global routing → recovery orchestration.

Azure upgrade (design only): AKS, Azure Front Door, Azure Backup.

## Setup on Windows / Linux / macOS
Use Python 3.11–3.13 (verified on 3.13). For Windows, WSL Ubuntu is recommended for C projects. No C compiler is required for this workflow. No third-party Python package is needed.

```bash
python -m venv .venv
# Linux/WSL/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python run.py
python -m unittest -v
```

Open `output/demo.html` in your browser or inspect `output/result.json`. The committed `demo/` folder contains actual outputs captured during verification. Use `python run.py --output another-output` for a separate result folder. The workflow always starts with fresh synthetic state. Do not use `python -O` because the demo includes explicit assertion checks.

## Step-by-step implementation
1. Write primary. Inspect the relevant implementation in `project.py` and `core.py` before continuing.
2. replicate checkpoint. Inspect the relevant implementation in `project.py` and `core.py` before continuing.
3. add unreplicated record. Inspect the relevant implementation in `project.py` and `core.py` before continuing.
4. simulate outage. Inspect the relevant implementation in `project.py` and `core.py` before continuing.
5. deny unapproved failover. Inspect the relevant implementation in `project.py` and `core.py` before continuing.
6. approve failover and measure lost keys. Inspect the relevant implementation in `project.py` and `core.py` before continuing.

## Local HTTP demo
```bash
python server.py --port 8080
# In another terminal:
curl http://127.0.0.1:8080/health
curl http://127.0.0.1:8080/demo
```
The HTTP server is loopback-only and returns a fresh demo result, not an authenticated production API.

## Files
- `project.py`: project-specific orchestration, fixtures, scenario assertions.
- `core.py`: reusable portfolio components; includes code not used by this particular project.
- `device.c`: shared host-side C simulation; only used by applicable workflows.
- `run.py`, `server.py`: CLI/browser output and local HTTP interface.
- `test_project.py`: fresh-state end-to-end and repeatability tests.
- `demo/`: captured JSON, HTML, test log and generated artifacts where applicable.
- `Dockerfile`, `.github/workflows/ci.yml`: optional container and CI examples; not executed here.

## Production gap / limitations
No real region, DNS, network or measured RTO/RPO; in-memory failure model only.
Before production use: validate real data and workload; implement authentication and secret management, observability, load tests, recovery tests, threat modeling, and integration tests against the actual target stack. Do not treat synthetic metrics as real-world results.

## Research references for next steps
- https://learn.microsoft.com/en-us/azure/architecture/reference-architectures/containers/aks-multi-region/aks-multi-cluster
