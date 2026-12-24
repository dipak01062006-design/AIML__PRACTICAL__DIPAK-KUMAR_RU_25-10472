# State: block -> what it is on ("table" or another block)
state = {"A": "table", "B": "A", "C": "table"}

def on(x, y):
    return state.get(x) == y

def on_table(x):
    return state.get(x) == "table"

def clear(x):
    return x in state and x not in state.values()

def is_valid(s):
    below = [v for v in s.values() if v != "table"]
    if len(below) != len(set(below)):       # two blocks on the same block
        return False
    for block in s:
        seen = set()
        while block != "table":
            if block in seen or block not in s:  # cycle or unknown block
                return False
            seen.add(block)
            block = s[block]
    return True

def move(x, y):
    if clear(x) and x != y and (y == "table" or clear(y)):
        state[x] = y
        print(f"Moved {x} onto {y}")
    else:
        print(f"Cannot move {x} onto {y}")

print("State:", state)
print("Valid:", is_valid(state))
print("on(B, A):", on("B", "A"))
print("on_table(C):", on_table("C"))
print("clear(A):", clear("A"))
move("A", "C")
move("B", "C")
print("New state:", state)