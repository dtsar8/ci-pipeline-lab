import subprocess, sys, json
def test_run():
    out = subprocess.check_output([sys.executable, "app/main.py"], text=True)
    data = json.loads(out)
    assert data["status"] == "ok"
    assert data["service"] == "ci-pipeline-lab"
