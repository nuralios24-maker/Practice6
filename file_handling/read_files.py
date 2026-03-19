# "r" - Read

f = open("1.txt")
print(f.read())

with open("1.txt", "r") as f:
    content = f.read()
    print(content)