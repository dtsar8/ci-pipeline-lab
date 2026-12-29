import os, json
def main():
    env = os.environ.get("APP_ENV", "dev")
    print(json.dumps({"service": "ci-pipeline-lab", "env": env, "status": "ok"}))
if __name__ == "__main__":
    main()
