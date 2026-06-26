print("Hello World!")

def Hello():
    print("Hello World!")
Hello()

for x in range(1,6):
    print(x,"squared is",x*x)

for x in range(5,0,-1):
    print(x)
print("Blastoff!")

sum = 0
for i in range(1,11):
    sum = sum + (i*i)
print("sum of first 10 squares is", sum)

gpa = 3.4
if gpa > 2.0:
    print("Your applicaqtion is accepted.")
else:
    print("Your application is denied.")

number = 1
while number < 200:
    number = number * 2
    print(number,end=" ")

def add_numbers(num1, num2):
    sum = num1 + num2
    print("Sum: ", sum)

add_numbers(5, 4)

#function definition
def find_square(num):
    result = num * num
    return result

#function call
square = find_square(3)
print("Square: ", square)

#1.Request for user input
name = input("Enter your name: ")
#2. Print User's input. This line of code uses concatenation
print("Your name is " + name + ".")
print("\n")

#1.Request for user input
users_choice = input("Do you want to continue? (Yes/No)")
#2. Print User's input. This line of code uses concatenation
print("You have chosen " + users_choice + "." )

#Accepting an input and typecasting to an integer
number = int(input("Type an integer: "))
addition = number + 7

#Printing the output

print(addition)


#Accepting an input and typecasting to a floating point number
number = float(input("Type a number: "))
Addition = number + 7

#Printing the output

print(Addition)
