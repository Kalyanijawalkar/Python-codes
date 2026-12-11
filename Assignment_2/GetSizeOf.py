import sys

a = 10
b = 11.5
c = "kalyani"
d = [10,20,30]

print("Integer Size:", sys.getsizeof(a), "bytes")
print("Float Size:", sys.getsizeof(b), "bytes")
print("String Size", sys.getsizeof(c), "bytes")
print("List Size:", sys.getsizeof(d), "bytes")

# Purpose of getsizeof() is used to determne the memory size of a Python object in bytes.
# Memory size is different for differt data types bzthe internal structur of every data type is different.