from app.tasks import load_task
from app.graders import grade
from app.models import Observation, Action, StepResult

class FinancialAuditEnv:

    def __init__(self, task_name="easy"):
        self.task_name = task_name
        self.max_steps = {"easy": 4, "medium": 6, "hard": 10}[task_name]

    def reset(self):
        self.steps = 0
        self.done = False
        self._state, self.truth = load_task(self.task_name)
        return self._state

    def step(self, action_dict):
        action = Action(**action_dict)

        if self.done:
            return StepResult(
                observation=self._state,
                reward=0.0,
                done=True,
                info={"error": "episode_done"}
            )

        self.steps += 1
        self._state.history.append(action.json())

        if action.action_type == "fix_formula" and action.target:
            self._state.spreadsheet[action.target] = action.content

        if action.action_type in ["approve_report", "reject_report"]:
            self.done = True

        base = grade(self._state, self.truth, self._state.history)

        progress = len(self._state.history) / self.max_steps
        efficiency = max(0, 1 - (self.steps / self.max_steps))

        reward = 0.6 * base + 0.2 * progress + 0.2 * efficiency

        if action.action_type == "request_info":
            reward -= 0.1

        reward = max(0.0, min(1.0, reward))

        if self.steps >= self.max_steps:
            self.done = True

        return StepResult(
            observation=self._state,
            reward=reward,
            done=self.done,
            info={"base_score": base}
        )

    def state(self):
        return self._state