# This will combine
a = "This one is with backslash"\
" and will combine with the one below"

# This will not combine and is truely multiline
b = """This one will not combine with below
as it is a truely multiline template string"""

# These will combine
c = ("This one is with bracket "
     " and will combine with the one below")

print(a)
print(b)
print(c)

print("++++++++++++++++++++++++++++++++++++++++++")

d = "Hello"

print("accessing string elements from 0 to n-1")
print(d[0])
print(d[4])

print("accessing string elements from -n to -1 i.e. backward")
print(d[-1])
