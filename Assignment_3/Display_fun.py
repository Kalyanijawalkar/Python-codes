import sys

Name = (input("Enter your name: "))
Age = int(input("Enter your age: "))


print(type(Name))
print(id(Name))
print(sys.getsizeof(Name))

print(type(Age))
print(id(Age))
print(sys.getsizeof(Age))
