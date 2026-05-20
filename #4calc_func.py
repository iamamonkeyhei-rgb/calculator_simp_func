#4calc_func

print("Simple calculator\n")

def add(p,y):
    addition = p + y
    return addition

def sub(p,y):
    subtraction = p - y
    return subtraction

def mul(p,y):
    multi = p * y
    return multi

def div(p,y):
    division = p / y
    return division

print("Type a for addition")
print("Type s for subtraction")
print("Type m for multiplication")
print("Type d for division")


choice = str(input("Enter your choice:\n "))

num1 = int(input("Enter the first number:"))
num2 = int(input("Enter the second number:"))


if choice == 'a':
    print(add(num1,num2))
elif choice == 's':
    print(sub(num1,num2))
elif choice == 'm':
    print(mul(num1,num2))
elif choice == 'd':
    print(div(num1,num2))
else:
    print("Please enter a, s, m or d")