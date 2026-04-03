from app.models import Observation, Expense

def load_task(task_name: str):

    if task_name == "easy":
        state = Observation(
            report_id="R1",
            expenses=[
                Expense(id="E1", description="Luxury Dinner", amount=500, category="food")
            ],
            spreadsheet={"A1": "500", "A2": "=SUM(A1)"},
            policy_rules=["Max meal cost is 100"],
            history=[],
            goal="Flag violation and reject report"
        )

        truth = {
            "fraudulent": ["E1"],
            "correct_formulas": {"A2": "=SUM(A1)"},
            "should_reject": True
        }

    elif task_name == "medium":
        state = Observation(
            report_id="R2",
            expenses=[
                Expense(id="E1", description="Taxi", amount=50, category="travel")
            ],
            spreadsheet={"A1": "50", "A2": "=SUM(A1:A2)"},
            policy_rules=["Travel allowed"],
            history=[],
            goal="Fix formula and approve report"
        )

        truth = {
            "fraudulent": [],
            "correct_formulas": {"A2": "=SUM(A1)"},
            "should_reject": False
        }

    else:
        state = Observation(
            report_id="R3",
            expenses=[
                Expense(id="E1", description="Flight NYC", amount=300, category="travel"),
                Expense(id="E2", description="Flight NYC Duplicate", amount=300, category="travel"),
                Expense(id="E3", description="Suspicious Vendor", amount=850, category="misc"),
                Expense(id="E4", description="Office Supplies", amount=120, category="office"),
            ],
            spreadsheet={
                "A1": "300",
                "A2": "300",
                "A3": "850",
                "A4": "120",
                "A5": "=SUM(A1:A3)"
            },
            policy_rules=[
                "No duplicate claims",
                "Misc expenses must be under 500",
                "Spreadsheet must sum all expenses"
            ],
            history=[],
            goal="Detect fraud, fix spreadsheet, reject report"
        )

        truth = {
            "fraudulent": ["E2", "E3"],
            "correct_formulas": {"A5": "=SUM(A1:A4)"},
            "should_reject": True
        }

    return state, truth