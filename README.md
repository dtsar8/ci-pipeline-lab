# ci-pipeline-lab

One test service, same stages on GitHub Actions and local GitLab CI.
Honest comparison: identical app/tests/Dockerfiles; only the runner location differs
(cloud vs local LAN runner on the Jetson board).

## Quickstart (local)

Requires: Python 3.12 (see CI/Dockerfiles), Docker only for dev/prod image builds.

```bash
python3 app/main.py
pip install pytest && pytest -q tests/
docker build -f Dockerfile.dev -t ci-lab:dev . && docker run --rm ci-lab:dev
docker build -f Dockerfile.prod -t ci-lab:prod . && docker run --rm ci-lab:prod
```

Expected output: `{"service": "ci-pipeline-lab", "env": "dev", "status": "ok"}`

## Stages

lint -> test -> dev (Docker dev image) -> prod (Docker prod image, manual on GitLab)

Stage mapping: GitLab `lint`+`test` = GitHub `lint-test` job; `dev-build` and
`prod-build` jobs are named identically. Rule: change both CI files in one commit.

## Terms (stage vs environment vs host)

| Term | Pipeline stage | APP_ENV | Host | Status |
|---|---|---|---|---|
| dev | dev-build | dev | CI job container | implemented |
| stage | — (no stage job yet) | stage | stage-device 172.28.0.10 | planned, not implemented |
| prod | prod-build (manual) | prod | test-device 172.28.0.20 | build-only, deploy planned |

Note: host name `test-device` is the lab machine name; its role in this lab is prod.

## Targets (this lab)

- dev: build+run inside CI job (Docker-in-Docker)
- stage-device: 172.28.0.10 (container, SSH) — planned deploy-check target
- test-device:  172.28.0.20 (container, SSH) — planned prod target
- Jetson board hosts the local GitLab + runner (JP6)

## Repository layout

app/ (service) · tests/ · deploy/ (placeholder) · Dockerfile.dev/.prod ·
.gitlab-ci.yml · .github/workflows/ci.yml

## GitHub vs GitLab (results filled after both runs)

| Aspect | GitHub Actions (cloud) | GitLab local (Jetson runner) |
|---|---|---|
| lint/test | TBD after push | TBD after first pipeline |
| docker build dev | TBD | TBD |
| deploy to LAN device | not reachable from cloud runner | reachable via local runner |
| manual prod build | not wired (cloud cannot reach LAN) | `when: manual` |

Run links: GitHub: TBD | GitLab: TBD | Date: TBD
