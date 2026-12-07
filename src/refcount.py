import sys

a = 1
print(sys.getrefcount(a))
b = a
print(sys.getrefcount(a))