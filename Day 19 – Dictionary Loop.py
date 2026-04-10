# =========================
# Day 19: Dictionary Loop
# =========================

d = {"a": 1, "b": 2, "c": 3}

print("Keys and Values:")
for key in d:
    print(key, d[key])

print("\nUsing items():")
for k, v in d.items():
    print(k, v)