data = [  # income (thousand/month), credit score, actually approved (1/0)
    (60, 750, 1), (25, 600, 0), (45, 710, 1), (80, 640, 1), (30, 720, 0),
    (55, 680, 0), (90, 800, 1), (20, 550, 0), (38, 760, 1), (70, 705, 1),
]

def classify(income, score):
    return 1 if income >= 40 and score >= 650 else 0

tp = fp = fn = tn = 0
for income, score, actual in data:
    pred = classify(income, score)
    if pred and actual: tp += 1
    elif pred: fp += 1
    elif actual: fn += 1
    else: tn += 1

precision = tp / (tp + fp) if tp + fp else 0
recall = tp / (tp + fn) if tp + fn else 0
f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0

print(f"TP={tp} FP={fp} FN={fn} TN={tn}")
print(f"Precision = {precision:.3f}")
print(f"Recall    = {recall:.3f}")
print(f"F1-score  = {f1:.3f}")