s = input()

n = s.split("+")
n.sort(key = int)
s = "+".join(n)

print(s)
