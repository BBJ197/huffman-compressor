with open("notes.txt", "rb") as f:
    data = f.read()

f = {}
for i in data:
    f[i] = f.setdefault(i, 0) + 1

print(f)