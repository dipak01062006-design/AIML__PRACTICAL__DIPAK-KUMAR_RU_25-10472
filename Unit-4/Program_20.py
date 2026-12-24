from itertools import product

P_B, P_E = 0.001, 0.002
P_A = {(True, True): 0.95, (True, False): 0.94,
       (False, True): 0.29, (False, False): 0.001}
P_J = {True: 0.90, False: 0.05}
P_M = {True: 0.70, False: 0.01}

def p(prob, value):
    return prob if value else 1 - prob

def joint(b, e, a, j, m):
    return (p(P_B, b) * p(P_E, e) * p(P_A[(b, e)], a)
            * p(P_J[a], j) * p(P_M[a], m))

print(f"P(J, M, A, not B, not E) = {joint(False, False, True, True, True):.6f}")

def total(b_values):
    return sum(joint(b, e, a, True, True)
               for b in b_values
               for e, a in product([True, False], repeat=2))

posterior = total([True]) / total([True, False])
print(f"P(Burglary | John calls, Mary calls) = {posterior:.4f}")