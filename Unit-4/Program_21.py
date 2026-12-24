# MYCIN style, positive CF
rules = [
    ({"fever", "cough"}, "flu", 0.8),
    ({"body_ache"}, "flu", 0.6),
    ({"sneezing", "cough"}, "cold", 0.7),
]
# user's certainty about each symptom (0 to 1)
evidence = {"fever": 0.9, "cough": 0.8, "body_ache": 0.7, "sneezing": 0.3}

def combine(a, b):
    return a + b * (1 - a)

result = {}
for conditions, conclusion, rule_cf in rules:
    if all(c in evidence for c in conditions):
        cf = min(evidence[c] for c in conditions) * rule_cf
        result[conclusion] = combine(result.get(conclusion, 0), cf)

for disease, cf in sorted(result.items(), key=lambda x: -x[1]):
    print(f"{disease}: confidence {cf:.3f}")