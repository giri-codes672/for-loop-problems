# 1. Print each number and its square
print("1. Number and Square")
numbers = [1, 2, 3, 4, 5]

for num in numbers:
    print("Number:", num, "Square:", num ** 2)

print("\n---------------------------")

# 2. Print each character with its index
print("2. Characters and Index")

def print_characters(text):
    for index in range(len(text)):
        print("Index:", index, "Character:", text[index])

string = input("Enter a string: ")
print_characters(string)

print("\n---------------------------")

# 3. Sum of even numbers
print("3. Sum of Even Numbers")

numbers = [10, 15, 20, 25, 30, 35, 40]
sum_even = 0

for num in numbers:
    if num % 2 == 0:
        sum_even += num

print("Sum of Even Numbers:", sum_even)

print("\n---------------------------")

# 4. Print dictionary key-value pairs
print("4. Dictionary Key-Value Pairs")

student = {
    "Name": "Giribabu",
    "Age": 22,
    "Course": "Python"
}

for key, value in student.items():
    print(key, ":", value)

print("\n---------------------------")

# 5. Print numbers divisible by 3 or 5 from 1 to 100
print("5. Numbers Divisible by 3 or 5")

numbers = []

for i in range(1, 101):
    numbers.append(i)

for num in numbers:
    if num % 3 == 0 or num % 5 == 0:
        print(num, end=" ")
