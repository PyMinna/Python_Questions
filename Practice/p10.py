# Check if two strings are anagrams.

# Inp : s1 = "Silent", s2 = "Listen"
# Out: True

# Inp : s1 = "Hey", s2 = "Hi"
# Out: False

a = (input("Enter first string: "))
b = (input("Enter second string: "))

d1 = {}
d2 = {}

for i in a:
    if i in d1:
        d1[i] += 1
    else:
        d1[i] = 1

for j in b:
    if j in d2:
        d2[j] += 1
    else:
        d2[j] = 1

if d1 == d2:
    print(True)
else:
    print(False)

            