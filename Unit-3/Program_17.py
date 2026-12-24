# India, simplified rules
def check(age, citizen, passed_test):
    result = {}
    result["Voting"] = age >= 18 and citizen
    result["Driving (car)"] = age >= 18 and passed_test
    result["Employment"] = age >= 18   # simplified: adult employment
    return result

age = int(input("Age: "))
citizen = input("Indian citizen? (y/n): ").lower() == "y"
passed = input("Passed driving test? (y/n): ").lower() == "y"

for name, ok in check(age, citizen, passed).items():
    print(f"{name}: {'Eligible' if ok else 'Not eligible'}")