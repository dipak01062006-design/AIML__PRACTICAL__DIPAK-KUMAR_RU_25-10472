def predict(attendance, internal):   # both out of 100
    if attendance >= 75 and internal >= 70:
        return "Likely to score well"
    if attendance >= 60 and internal >= 40:
        return "Likely to pass"
    return "At risk, needs academic support"

attendance = float(input("Attendance %: "))
internal = float(input("Internal marks (out of 100): "))
print("Prediction:", predict(attendance, internal))