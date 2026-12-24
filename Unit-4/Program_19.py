p_d = 0.01          # P(Disease)
p_pos_d = 0.95      # P(Positive | Disease)
p_pos_nd = 0.05     # P(Positive | No disease)

p_pos = p_pos_d * p_d + p_pos_nd * (1 - p_d)
p_d_pos = p_pos_d * p_d / p_pos
p_d_neg = (1 - p_pos_d) * p_d / (1 - p_pos)

print(f"P(Positive)           = {p_pos:.4f}")
print(f"P(Disease | Positive) = {p_d_pos:.4f}")
print(f"P(Disease | Negative) = {p_d_neg:.6f}")