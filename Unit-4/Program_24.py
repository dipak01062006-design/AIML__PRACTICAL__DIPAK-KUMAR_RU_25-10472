tree = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]
count = 0

def minimax(node, is_max):
    global count
    if isinstance(node, int):
        count += 1
        return node
    values = [minimax(c, not is_max) for c in node]
    return max(values) if is_max else min(values)

def alphabeta(node, is_max, alpha=float("-inf"), beta=float("inf")):
    global count
    if isinstance(node, int):
        count += 1
        return node
    best = float("-inf") if is_max else float("inf")
    for child in node:
        v = alphabeta(child, not is_max, alpha, beta)
        if is_max:
            best = max(best, v)
            alpha = max(alpha, best)
        else:
            best = min(best, v)
            beta = min(beta, best)
        if alpha >= beta:
            break
    return best

value = minimax(tree, True)
print(f"Min-Max: value = {value}, leaves checked = {count}")
count = 0
value = alphabeta(tree, True)
print(f"Alpha-Beta: value = {value}, leaves checked = {count}")