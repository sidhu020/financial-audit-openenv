from pydantic import BaseModel
from typing import List, Dict, Optional, Literal

class Expense(BaseModel):
    id: str
    description: str
    amount: float
    category: str

class Observation(BaseModel):
    report_id: str
    expenses: List[Expense]
    spreadsheet: Dict[str, str]
    policy_rules: List[str]
    history: List[str]
    goal: str
    last_action_error: Optional[str] = None

class Action(BaseModel):
    action_type: Literal[
        "flag_expense",
        "fix_formula",
        "approve_report",
        "reject_report",
        "request_info"
    ]
    target: Optional[str] = None
    content: Optional[str] = None

class StepResult(BaseModel):
    observation: Observation
    reward: float
    done: bool
    info: Dict