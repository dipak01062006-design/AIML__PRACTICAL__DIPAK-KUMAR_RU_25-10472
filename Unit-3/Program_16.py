network = {
    ("Tweety", "is_a", "Canary"),
    ("Canary", "is_a", "Bird"),
    ("Bird", "is_a", "Animal"),
    ("Bird", "has", "Wings"),
    ("Bird", "can", "Fly"),
    ("Animal", "can", "Breathe"),
}

def forward_chain(facts):
    facts = set(facts)
    while True:
        new = set()
        for x, r1, y in facts:
            if r1 != "is_a":
                continue
            for a, r2, b in facts:
                if a == y and (x, r2, b) not in facts:  # inheritance
                    new.add((x, r2, b))
        if not new:
            return facts
        facts |= new

all_facts = forward_chain(network)
print("Inferred facts:")
for fact in sorted(all_facts - network):
    print(" ", *fact)