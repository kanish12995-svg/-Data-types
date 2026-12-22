#list data type in python that is ordered and mutable that allows duplicate values and represented by [] 
#operations over  string 

fruits = ["Apple", "Banana", "Mango", "Orange"]

print(fruits)
print(fruits[0])
print(fruits[2])
fruits.append("Lichi")
print(fruits)
fruits.insert(5,"Strawberries")
print(fruits)
fruits.remove("Banana")
print(fruits)

#operations over number
numbers = [10, 20, 30, 40]

numbers.append(50)
numbers.insert(1, 15)
numbers.remove(30)
numbers.reverse

print(numbers)
print("Maximum",max(numbers))
print("Minimum",min(numbers))
print("sum",sum(numbers))
print("length",len(numbers))


# tuple data type in python A Tuple is an ordered and immutable collection. It allows duplicate values and represented by (). 
numbers = (10, 20, 30, 40)
numbers = (10, 20, 30, 40)

new_list = list(numbers)

new_list.append(50)

print(new_list)
print(numbers.count)
print(numbers.index)
print(new_list)
# A Dictionary stores data in key-value pairs. It is mutable and maintains insertion order.
student = {
    "name": "Munish",
    "age": 23,
    "course": "MCA",
    "marks": 80
}

print(student)
print(student["name"])
print(student["course"])
# operations over a dictionary add ,update , del
student["city"] = "Una"
student["age"] = 22
print(student)
del student["city"]
print(student)