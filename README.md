# ci-pipeline-lab

Ein Testdienst mit denselben Stufen in GitHub Actions und lokalem GitLab CI:
identischer Code und identische Tests/Dockerfiles,honest Vergleich nur über den
Runner-Standort (Cloud vs. lokaler LAN-Runner auf der Jetson-Platine).

## Schnellstart (lokal)

Voraussetzungen: Python 3.12 (siehe CI/Dockerfiles), Docker nur für Image-Builds.

```bash
python3 app/main.py
pip install pytest && pytest -q tests/
docker build -f Dockerfile.dev -t ci-lab:dev . && docker run --rm ci-lab:dev
docker build -f Dockerfile.prod -t ci-lab:prod . && docker run --rm ci-lab:prod
```

Erwartete Ausgabe: `{"service": "ci-pipeline-lab", "env": "dev", "status": "ok"}`

## Stufen

lint -> test -> dev (Docker-Dev-Image) -> prod (Docker-Prod-Image, manuell in GitLab)

Zuordnung: GitLab `lint`+`test` = GitHub-Job `lint-test`; `dev-build` und
`prod-build` heißen identisch. Regel: beide CI-Dateien in einem Commit ändern.

## Begriffe (Stufe vs. Umgebung vs. Host)

| Begriff | Pipeline-Stufe | APP_ENV | Host | Status |
|---|---|---|---|---|
| dev | dev-build | dev | CI-Job-Container | umgesetzt |
| stage | deploy-stage | stage | stage-device 172.28.0.10 | geplant, nicht umgesetzt |
| prod | prod-build (manuell) | prod | test-device 172.28.0.20 | Build + Deploy (Pipeline 5) |

Hinweis: `test-device` ist der Laborname; seine Rolle hier ist prod.

## Ziele (dieses Labor)

- dev: Build + Lauf im CI-Job (Docker-in-Docker)
- stage-device: 172.28.0.10 (Container, SSH) — Deploy-Ziel (erfolgreich verifiziert)
- test-device: 172.28.0.20 (Container, SSH) — Prod-Ziel (erfolgreich verifiziert)
- Die Jetson-Platine hostet lokales GitLab + Runner (JP6)

## GitHub vs. GitLab (wird nach beiden Läufen gefüllt)

| Aspekt | GitHub Actions (Cloud) | GitLab lokal (Jetson-Runner) |
|---|---|---|
| lint/test | success (Run 52417721144) | success (Pipeline 2) |
| Docker-Build dev | success | success |
| Deploy auf LAN-Gerät (stage 172.28.0.10 / prod 172.28.0.20) | von Cloud-Runner nicht erreichbar | success (Pipeline 5: deploy-stage + deploy-prod) |
| Manueller Prod-Build | nicht verdrahtet (Cloud erreicht LAN nicht) | `when: manual`, prod-build success on Jetson runner |

---

## English (additional)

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
| stage | deploy-stage | stage | stage-device 172.28.0.10 | planned, not implemented |
| prod | prod-build (manual) | prod | test-device 172.28.0.20 | build + deploy (pipeline 5) |

Note: host name `test-device` is the lab machine name; its role in this lab is prod.

## Targets (this lab)

- dev: build+run inside CI job (Docker-in-Docker)
- stage-device: 172.28.0.10 (container, SSH) — deploy target (verified)
- test-device:  172.28.0.20 (container, SSH) — prod target (verified)
- Jetson board hosts the local GitLab + runner (JP6)

## Repository layout

app/ (service) · tests/ · deploy/ (SSH deploy jobs described in deploy/README.md) · Dockerfile.dev/.prod ·
.gitlab-ci.yml · .github/workflows/ci.yml

## GitHub vs GitLab (results filled after both runs)

| Aspect | GitHub Actions (cloud) | GitLab local (Jetson runner) |
|---|---|---|
| lint/test | success (run 52417721144) | success (pipeline 2) |
| docker build dev | success | success |
| deploy to LAN devices (stage 172.28.0.10 / prod 172.28.0.20) | not reachable from cloud runner | success (pipeline 5: deploy-stage + deploy-prod) |
| manual prod build | not wired (cloud cannot reach LAN) | `when: manual`, prod-build success on Jetson runner |

Runs: GitHub 52417721144 | GitLab pipeline 2 (LAN) | 2026-12-29
