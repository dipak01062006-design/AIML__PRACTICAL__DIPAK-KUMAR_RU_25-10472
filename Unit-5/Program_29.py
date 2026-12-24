tp = int(input("True Positive: "))
tn = int(input("True Negative: "))
fp = int(input("False Positive: "))
fn = int(input("False Negative: "))

total = tp + tn + fp + fn
if total == 0:
    print("No data")
else:
    print("\n            Pred +  Pred -")
    print(f"Actual +   {tp:6}  {fn:6}")
    print(f"Actual -   {fp:6}  {tn:6}")
    print(f"Accuracy = {(tp + tn) / total * 100:.2f}%")