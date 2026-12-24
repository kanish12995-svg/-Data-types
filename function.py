# # Create a function to calculate the average of five numbers.
def ave_number(a,b,c,d,e):
    return a+b+c+d+e
dived=ave_number(4,5,6,7,8,)
result=dived/5
print(result)
# Create a function to find the largest of three numbers

def largest_number(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c

result = largest_number(30, 20, 15)
print("Largest number:", result)

# # Q. Write a Python program using a function that accepts two numbers as arguments, calculates their sum, returns the result, and checks whether the sum is even or odd using an if-else statement.
def  calculate_sum(a,b):
    print("sum of two numbers")
    return a+b
result=calculate_sum(8,9)
print(result)
if result %2 == 0:
    print(" that is even number")
else:
    print("that is odd number")
# . Write a Python program using a function to calculate the sum of two numbers entered by the user and check whether the result is even or odd.   
def calculate_sum():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a + b
    return result

result = calculate_sum()

print("Sum =", result)

if result % 2 == 0:
    print("That is even number")
else:
    print("That is odd number")