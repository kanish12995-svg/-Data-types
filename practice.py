# Q.1 Create a list of 10 numbers and print only even numbers.
num=[2,3,4,5,6,7,8,9,12,15,19,21]
for i in num :
    if i % 2==0:
        print(i)
# Q.2 create a list of numbers and print only odd numbers.
num=[2,3,4,5,6,7,8,9,12,15,19,21]
print("odd numbers")
for i in num:
    if i % 2!=0:
        print(i)
        
        
# Q.3 Find the second-largest number in a list.
num=[42,33,44,65,76,87,48,89,12,15,19,21]
num.sort()
print(" second-largest number",num[-2])


# Q.4 Remove duplicate elements from a list.
num=[42,33,44,65,76,87,48,89,12,15,19,21,44,33,76,65,12,15]
unique=list((set(num)))
print(unique)

# Create a tuple and find the sum of all elements.
num= (25,23,45,67,34,89,90,10,)
print( "sum of all numbers",sum(num))
# Convert a list into a tuple.
list=[10,15,34,67,89,]
new_tuple=tuple(list)
print(new_tuple)
# Create a student dictionary and calculate the average marks of 5 subjects.
Student= {
    "English":78,
    "Hindi":98,
    "Mathematics":67,
    "computer_science":78,
    "Sanskrit":89
}
total = sum(Student.values())

average = total / len(Student)
print(total)
print(average)