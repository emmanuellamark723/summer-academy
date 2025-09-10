name = "James Paul"

print(name[0])
print(name[7])
print(name[9])
print("Length:", len(name))
print("free" in txt)
print("expensive" not in txt)
print(name[2:7])

print("-- Loopting through a string")
for x in name:
    print(x)

print("-- if statement--")
if "free" in txt:
    print("Yes, 'free' is present")
    
if "expensive" not in txt:
    print("Yes, 'expensive' is not present ")
