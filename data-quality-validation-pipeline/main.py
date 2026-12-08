import math

def validate(rows):
    issues = []
    seen = set()
    for i, row in enumerate(rows):
        key = row.get("id")
        if not isinstance(key, str) or not key.strip():
            issues.append((i, "missing_id"))
        elif key in seen:
            issues.append((i, "duplicate_id"))
        else:
            seen.add(key)
        amount = row.get("amount")
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or not math.isfinite(amount) or amount < 0:
            issues.append((i, "invalid_amount"))
    return issues

if __name__ == "__main__":
    print(validate([{"id":"A","amount":12},{"id":"A","amount":-1}]))
