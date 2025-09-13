# Simple rule-based categorizer placeholder.
# Replace with an ML model (spaCy/sklearn) for production.
CATEGORIES = {
    "food": ["restaurant","cafe","pizza","burger","hut","starbucks"],
    "transport": ["uber","lyft","taxi","bus","train","metro","flight"],
    "groceries": ["supermarket","grocery","bigbasket","store"],
    "entertainment": ["netflix","spotify","movie","cinema","game"],
    "rent": ["rent","apartment","hostel"]
}

def categorize_expense(description: str) -> str:
    desc = description.lower()
    for cat, tokens in CATEGORIES.items():
        for t in tokens:
            if t in desc:
                return cat
    return "other"
