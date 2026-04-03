from fastapi import FastAPI
import uuid
from typing import Dict
from app.env import FinancialAuditEnv
from app.models import Action

app = FastAPI()
envs: Dict[str, FinancialAuditEnv] = {}

@app.post("/reset")
def reset(req: dict):
    task = req.get("task", "easy")
    task_id = str(uuid.uuid4())

    env = FinancialAuditEnv(task)
    obs = env.reset()

    envs[task_id] = env
    return {"task_id": task_id, "observation": obs.dict()}

@app.post("/step")
def step(task_id: str, action: dict):
    env = envs.get(task_id)

    result = env.step(action)

    return {
        "observation": result.observation.dict(),
        "reward": result.reward,
        "done": result.done,
        "info": result.info
    }

@app.get("/state")
def state(task_id: str):
    return envs[task_id].state().dict()