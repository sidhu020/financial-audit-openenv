def grade(state, truth, history):
    score = 0.0

    flagged = [h for h in history if "flag_expense" in h]
    correct = sum(1 for f in flagged if any(fid in f for fid in truth["fraudulent"]))
    false = len(flagged) - correct

    if truth["fraudulent"]:
        score += min(correct / len(truth["fraudulent"]), 1.0) * 0.4

    score -= min(false * 0.05, 0.2)

    correct_formula = sum(
        1 for k, v in truth["correct_formulas"].items()
        if state.spreadsheet.get(k) == v
    )
    score += (correct_formula / len(truth["correct_formulas"])) * 0.2

    approved = any("approve_report" in h for h in history)
    rejected = any("reject_report" in h for h in history)

    if truth["should_reject"]:
        if rejected:
            score += 0.2
        elif approved:
            score -= 0.2
    else:
        if approved:
            score += 0.2
        elif rejected:
            score -= 0.2

    seq = " ".join(history)

    if "flag_expense" in seq and "fix_formula" in seq:
        score += 0.05

    if "fix_formula" in seq and ("approve_report" in seq or "reject_report" in seq):
        score += 0.05

    steps = len(history)
    if steps <= 4:
        score += 0.1
    elif steps > 8:
        score -= 0.1

    return max(0.0, min(score, 1.0))