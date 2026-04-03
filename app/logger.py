import json
import os

LOG_FILE = "/tmp/logs.json"

def save_run(task, score, steps, agent_name="default"):
    entry = {
        "task": task,
        "score": score,
        "steps": steps,
        "agent": agent_name
    }

    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w") as f:
            json.dump([], f)

    with open(LOG_FILE, "r") as f:
        data = json.load(f)

    data.append(entry)

    with open(LOG_FILE, "w") as f:
        json.dump(data, f, indent=2)

def load_logs():
    if not os.path.exists(LOG_FILE):
        return []
    with open(LOG_FILE, "r") as f:
        return json.load(f)