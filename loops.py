# loop :A loop is used to execute a block of code repeatedly until a specified condition is met.
#  for loop : A for loop is used to iterate over a sequence such as a list, tuple, string, or range. syntax
for i in range(1, 11):
    print(i)
# While Loop:A while loop executes a block of code as long as the given condition is True.syntax
i = 1

while i <= 10:
    print(i)
    i += 1
# Nested Loop :A loop inside another loop is called a nested loop.syntax
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)
# Q.1. Print numbers from 1 to 20 using for loop
    for i in range(1,20):
        print(i)
#  Q.2 print all odd numbers from 1 to 50.
for i in range(1,50):
    if i%2!=0:
        print(i)
# Q.3Calculate the sum of numbers from 1 to 100.
Total=0
for i in range(1,101):
    Total= Total+i
    print("sum",Total)
# Q.4 Print the multiplication table of 5.
i = 5
for i in range(6):
    for j in range(1, 11):
        print(i *j)
# Q.5 Find the factorial of a number using while loop.
num = 5
fact = 1
i = 1

while i <= num:
    fact = fact * i
    i += 1

print("Factorial:", fact)
    
    
# Reverse a number using while loop.
num = 12345
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reverse number:", reverse)
# Count the digits of a number.
num = 12345
count = 0

while num > 0:
    num = num // 10
    count += 1

print("Total digits:", count)
# Check whether a number is prime using a loop
num = 7
i = 2
is_prime = True

if num <= 1:
    is_prime = False
else:
    while i < num:
        if num % i == 0:
            is_prime = False
            break
        i += 1

if is_prime:
    print("Prime Number")
else:
    print("Not a Prime Number")