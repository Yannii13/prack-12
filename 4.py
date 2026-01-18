marks = [5, 4, 3, 5, 2, 5, 4, 3, 5, 5]
fiv = twos = 0

for m in marks:
    if m == 5:
        fiv += 1
    elif m == 2:
        twos += 1

print(fiv)
print(twos)