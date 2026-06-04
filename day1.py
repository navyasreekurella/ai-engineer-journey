def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if(b==0):
        return "cant divide by zero"
    return a/b

print("======Simple calculator======")
operation=input("Enter operation (add/sub/mul/div):")
a=float(input("enter first number:"))
b=float(input("enter second number:"))

if operation == "add":
    print("Result :",add(a,b))
elif operation == "sub":
    print("Result :",sub(a,b))
elif operation == "mul":
    print("Result :",mul(a,b))
elif operation == "div":
    print("Result :",div(a,b))
else:
    print("Invalid operation")