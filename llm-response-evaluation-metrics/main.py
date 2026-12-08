import re
from collections import Counter

def token_f1(prediction, reference):
    a = Counter(re.findall(r"\w+", prediction.casefold()))
    b = Counter(re.findall(r"\w+", reference.casefold()))
    overlap = sum((a & b).values())
    total = sum(a.values()) + sum(b.values())
    return 2 * overlap / total if total else 1.0

def evaluate(examples):
    scores = [token_f1(p,r) for p,r in examples]
    return sum(scores)/len(scores) if scores else None

if __name__ == "__main__":
    print(evaluate([("Paris France","Paris"),("Berlin","Berlin")]))
