a = 10
b = 10

print(id(a))
print(id(b))
# when we assign the same integer value to variables,both variables generally refer to the same integer object. Therefore, their id() values are coming the same.


a = [10]
b = [10]

print(id(a))
print(id(b))
#when we create two separate lists,Python cretes two diffrent list objects, their values are the same, but their id() values are different.