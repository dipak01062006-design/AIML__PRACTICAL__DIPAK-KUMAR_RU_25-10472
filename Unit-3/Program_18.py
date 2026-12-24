rules = [
    ({"engine_not_start", "lights_dim"}, "Battery is weak or dead"),
    ({"engine_not_start", "fuel_empty"}, "No fuel in the tank"),
    ({"overheating", "coolant_low"}, "Coolant leak"),
    ({"brake_noise"}, "Brake pads are worn"),
    ({"black_smoke"}, "Air filter or fuel injector problem"),
]
symptoms = ["engine_not_start", "lights_dim", "fuel_empty",
            "overheating", "coolant_low", "brake_noise", "black_smoke"]

facts = set()
for s in symptoms:
    if input(f"{s.replace('_', ' ')}? (y/n): ").lower() == "y":
        facts.add(s)

found = [fault for cond, fault in rules if cond <= facts]
print("Diagnosis:", ", ".join(found) if found else "Unknown, visit a mechanic")