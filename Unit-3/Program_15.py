# Literal: (positive?, predicate, args). Variables start with '?'
# KB: Man(x) -> Mortal(x), Man(Socrates). Prove: Mortal(Socrates)

def walk(t, s):
    while t in s:
        t = s[t]
    return t

def unify(a, b, s):
    if len(a) != len(b):
        return None
    for x, y in zip(a, b):
        x, y = walk(x, s), walk(y, s)
        if x == y:
            continue
        if x.startswith("?"):
            s[x] = y
        elif y.startswith("?"):
            s[y] = x
        else:
            return None
    return s

def resolve(c1, c2):
    results = []
    for p in c1:
        for q in c2:
            if p[0] != q[0] and p[1] == q[1]:
                s = unify(p[2], q[2], {})
                if s is not None:
                    rest = (c1 - {p}) | (c2 - {q})
                    results.append(frozenset(
                        (sign, name, tuple(walk(t, s) for t in args))
                        for sign, name, args in rest))
    return results

def prove(kb, goal):
    negated = frozenset([(not goal[0], goal[1], goal[2])])
    clauses = set(kb) | {negated}
    while True:
        new = set()
        for c1 in clauses:
            for c2 in clauses:
                for r in resolve(c1, c2):
                    if not r:
                        print("Empty clause derived from:", set(c1), "and", set(c2))
                        return True
                    new.add(r)
        if new <= clauses:
            return False
        clauses |= new

kb = [
    frozenset([(False, "Man", ("?x",)), (True, "Mortal", ("?x",))]),
    frozenset([(True, "Man", ("Socrates",))]),
]
goal = (True, "Mortal", ("Socrates",))
print("Theorem proved" if prove(kb, goal) else "Cannot be proved")