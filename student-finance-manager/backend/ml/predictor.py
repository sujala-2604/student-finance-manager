# Very simple predictor: sum of last 3 months average scaled.
def predict_spending(expenses):
    # expenses is a list of {"amount": float, "description": str, "category": str}
    if not expenses:
        return 0.0
    total = sum(e['amount'] for e in expenses)
    avg = total / max(1, len(expenses))
    # naive "next month" prediction: average * 30 (treating records as daily-ish)
    return round(avg * 30, 2)
