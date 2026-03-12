##Greeting
print("Hello, Python World!")

##Variables
name = "John"
age = 20
country = "Kenya"

print(f"My name is {name}, I am {age} years old, and I live in {country}")

##Basic arithmetic
a = 10
b = 5

print("\n Basic Arithmetic")
print(a + b)
print(a - b)
print(a * b)
print(a / b)

##Even Odd Checker
print("\n  Even Odd checker")
num = int(input("Enter your number:  "))
if num % 2 == 0:
    print(f"{num} is Even")
else:
    print(f"{num} is Odd")

##Simple Calculator
print("\n \n Simple Calculator")
num1 = int(input("Enter no. 1:  "))
num2 = int(input("Enter no. 2:  "))
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)

##List Operations
print("\n List Operations")
fruits = ["Apples", "Oranges","Peaches", "Lemons", "Watermelons"]
print(fruits)
print(fruits[0])#prints first fruit
print(fruits[4])#prints last fruit
fruits.append("Plums") #adds Plums to the list
print(fruits)
fruits.pop()#removes the first item
print(fruits)

##Loop through numbers
print("\n Loop Through Numbers ")
for x in range(1,11):
    print (x)

##Sum of Numbers
print("\n Sum of numbers:")
total = 0
for x in range(1,21):
    total+= x
print(total)


##Multiplication Table
print("\n Multiplication Table")
for i in range(1, 11):
    print("5 x", i, "=", 5 * i)

##Square of a number
print("\n Square of a number")
def square():
    num = int(input("Enter the no. you want to square:  "))
    print(num," squared is ", num**2)
square()

##Dictionary
print("\n Dictionary")
dict = {"name" : "John" , "age" : 20 ,"Course" : "Cyber security"}
for key,value in dict.items():
    print(key,value)

##Largest Number
print("\n Finding the largest number")
list = [4,7,1,9,3]
largest = max(list)
print("Largest number:", largest)

##Password checker
print("\n Password checker")
pswd = input("Enter your password:  ")
if len(pswd) >= 8 :
    print("Password is strong")

else:
    print("Password is too short")

##Number Guessing Game
print("\n Number Guessing Game")
secret_num = 24
guess = int(input("Enter your guess:    "))
if guess < (secret_num - 10):
    print("Too low")
elif guess > (secret_num + 10):
    print("Too high")
elif guess == secret_num:
    print("Correct!")

##Optional Challenge
print("\nFizzBuzz sequence")
for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)