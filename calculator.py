def addition(num1, num2):
	return num1 + num2

def subtraction(num1, num2):
        return num1 - num2

def multiplication(num1, num2):
	return num1 * num2

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print(f"Addition of {num1} and {num2} is ", addition(num1,num2))

print(f"Subtraction of {num1} and {num2} is ", subtraction(num1,num2))

print(f"Multiplication of {num1} and {num2} is ", multiplication(num1,num2))


