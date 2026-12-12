# This will combine
a = "This one is with backslash"\
" and will combine with the one below"

# This will not combine and is truly multiline
b = """This one will not combine with below
as it is a truly multiline template string"""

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

print()
print("++++++++++Slicing String++++++++++++++++++")
print(d[0:5]) # start to end -1
print(d[0:]) # start till end
print(d[:5]) # start to given end - 1
print(d[-1:]) # -start t0 end so for -1 it will start from end of string and move right
print(d[-5]) # -end to start so for -5 it will start from start (0) of string and move left

print()
print("++++++++++String Mutation++++++++++++++++++")
print(d[0])
# d[0] = 'M' # TypeError: 'str' object does not support item assignment
d = "Mello"
print(d)
print("d is a variable and thus can be reassigned / mutated")
print()
print("++++++++++String Replication++++++++++++++++++")
print("-" * 50)
print()
print("++++++++++String Search++++++++++++++++++")
print('e'in d)
print('z'in d)
print()
print("++++++++++Ordinal Values++++++++++++++++++")
print(ord('a'))
print(ord('A'))
msg = "Surreal"
print(type(msg))
print(id(msg))
