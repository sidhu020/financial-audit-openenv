import os
import json
import requests
from openai import OpenAI

API_BASE_URL = os.getenv("API_BASE_URL")
MODEL_NAME = os.getenv("MODEL_NAME")
API_KEY = os.getenv("HF_TOKEN")

client = OpenAI(api_key=API_KEY, base_url=API_BASE_URL)

SYSTEM = "You are a financial auditor. Respond ONLY with valid JSON."

def log_start(task):
    print(f"[START] task={task} env=financial-audit-openenv model={MODEL_NAME}", flush=True)

def log_step(step, action, reward, done, error):
    err = error if error else "null"
    print(f"[STEP] step={step} action={action} reward={reward:.2f} done={str(done).lower()} error={err}", flush=True)

def log_end(success, steps, rewards):
    rewards_str = ",".join(f"{r:.2f}" for r in rewards)
    print(f"[END] success={str(success).lower()} steps={steps} rewards={rewards_str}", flush=True)

def run(task):
    log_start(task)

    r = requests.post(f"{API_BASE_URL}/reset", json={"task": task}).json()
    task_id = r["task_id"]

    rewards = []
    done = False

    for step in range(1, 11):
        state = requests.get(f"{API_BASE_URL}/state", params={"task_id": task_id}).json()

        res = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": json.dumps(state)}
            ],
            temperature=0
        )

        try:
            action = json.loads(res.choices[0].message.content)
        except:
            action = {"action_type": "request_info"}

        step_res = requests.post(
            f"{API_BASE_URL}/step",
            params={"task_id": task_id},
            json=action
        ).json()

        reward = step_res["reward"]
        done = step_res["done"]
        error = step_res.get("info", {}).get("error")

        rewards.append(reward)

        log_step(step, json.dumps(action), reward, done, error)

        if done:
            break

    success = sum(rewards) > 0.6
    log_end(success, len(rewards), rewards)

if __name__ == "__main__":
    for t in ["easy", "medium", "hard"]:
        run(t)