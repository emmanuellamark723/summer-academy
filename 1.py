d = dict()
for x in enumerate(range(2)):
    d[x[0]] = x[1]
    print(d)
    d[x[1]+7] = x[0]
    print(d)
print(d)
