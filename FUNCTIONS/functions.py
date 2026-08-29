# def welcome():
#     name = input("ENTER YOUR NAME: ")
#     print("WELCOME " + name.title() + "!")
#     print("--------------------------------------------")

# # welcome()

# def welcome2(name):
#     print("WELCOME " + name.title() + "!")
#     print("--------------------------------------------")
    
# welcome2("john")

# def add(x, y):
#     return x + y    

# print(add(8, 3))

# def pow(x, y):
#     return x ** y

# print(pow(2, 3))

# def add(x, y):
#     print(x + y)
    
# add(8, 3)

# def person(name, age):
#     print("My name is {} and I am {} years old".format(name, age))
    
# person("Anthony", 15)

# def phone_(name="Phone"):
#     print("The number {} is registered".format(name))
    
# phone_("Redmi")

# def phone(name = "Phone", number = 8034530508):
#     print("The number {} is registered on this {} phone".format(name, number))
    
# phone("Redmi", 8036830509)
# phone()

# def student(name, class_):
#     return "{} is in {}".format(name, class_)

# # print(student(class_= "SS1", name = "Anthony"))

# def learn(*courses):
# #     print("I am learning the following courses:")
#     for course in courses:
#         print(course)
        
# learn("Python", "Java", "C++")


# def learn2(**courses):
#     print("I am learning the following courses:")
#     for key, value in courses.items():
#         print(f"{key}: {value}")

# learn2(Java="Object-oriented programming", C="System programming", C_plus="Extended C", Python="Scripting", JavaScript="Web development")

# def learn3(*courses, **details):
#     print("I am learning the following courses:")
#     for course in courses:
#         print(course)
#     print("\nCourse details:")
#     for key, value in details.items():
#         print(f"{key}: {value}")

# print(learn3("Python", "Java", "C++", Java="Object-oriented programming", C="System programming", C_plus="Extended C", Python="Scripting", JavaScript="Web development"))

# def dept(**teachers):
#     print("The names of the teachers in the department are:")
#     for key, value in teachers.items():
#         print(f"{key}: {value}")
        
# dept(John="Mathematics", Mary="Physics", Peter="Chemistry", Sarah="Biology")

#MULTIPLICATION FUNCTION
# def mult(num1, num2):
#     return num1 * num2

# POWER FUNCTION
# def pow(num, upp):
#     result = 1
#     for num2 in range (0, upp):
#         result = mult(result, num)
#     print(result)

# pow(4, 5)    

# ASSIGNMENT: RECURSION FUNCTION
# def forwardPrint(num):
#     """Print numbers from 1 through num without using recursion."""
#     if num < 1:
#         return

#     for value in range(1, num + 1):
#         print(value)

# forwardPrint(1000000)

# def countdown(number):
# #     """Print numbers recursively from number down to 1."""

#     if number < 1:
#         return

#     print(number)

#     countdown(number - 1)

# countdown(10)  

#LINEAR EQUATIONS FUNCTION
# def linearEquations():
#     name = input("ENTER YOUR NAME: ")
#     print("WELCOME TO LINEAR EQUATIONS " + name.title() + "!")
#     print("--------------------------------------------")
#     print("Enter the values a, b, c for the first equation")
#     a = int(input("a: "))
#     b = int(input("b: "))
#     c = int(input("c: "))
#     print("Enter the values d, e, f for the second equation")
#     d = int(input("d: "))
#     e = int(input("e: "))
#     f = int(input("f: "))

#     fir = mult(e, c)
#     sec= mult(b, f)
#     thi = mult(e, a)
#     fou= mult(b, d)
#     tot1 = float(fir - sec)
#     tot2 = float(thi - fou)
#     tot3 = int(int(tot1)/ int(tot2))
#     print("The value of x is " + str(tot3))

#     fir2 =mult(c, d)
#     sec2 = mult(f, a)
#     thi2 = mult(d, b)
#     fou2 = mult(a, e)
#     tot4 = float(fir2 - sec2)
#     tot5 = float(thi2 - fou2)
#     tot6 = int (int(tot4) / int(tot5))
#     print("The value of y is " + str(tot6))

#     print("-----------------------------------")
#     print("Thank you " + name.title() + "!")


#  QUADRATIC EQUATIONS FUNCTION
# import math
# def quadraticEquations(a, b, c):
# #    name = input("ENTER YOUR NAME: ")
# #    print("WELCOME TO QUADRATIC EQUATIONS " + name.title() + "!")
# #    print("""-------------------------------------------------------
# # Enter the values of the squared number, coefficient and constant""")

#    denominator = 2 * a
#    numerator1 = math.sqrt((pow(b, 2)) - (mult(4, (mult(a, c)))))
#    numerator2 = (mult(-1, b))
#    numerator_1 = numerator2 + numerator1
#    numerator_2 = numerator2 - numerator1

#    x1 = int(numerator_1 /denominator)
#    x2 = int(numerator_2 / denominator)
   
#    return x1, x2

# print(quadraticEquations(1, 4, 4))
    
 
# def greet(name="Guest"):
#     if name == "Guest":
#         print("Unauthorized access")
#     else:
#         print("Welcome, " + name + "!")
             
# greet("Guest")

# add = lambda x, y: x + y

# print(add(8, 3))

# name_ = lambda name: "Welcome, " + name + "!"
# print(name_("Victor"))

# teachers = [
#     ("John", "Mathematics"),
#     ("Mary", "Physics"), 
#     ("Peter", "Chemistry"),
#     ("Sarah", "Biology")
#     ]

# print(sorted(teachers, key=lambda x: x[1]))  # Sort by subject 
# print(sorted(teachers, key=lambda x: x[0]))  # Sort by name

# students = [
#     ("John",70),
#     ("Jane",90),
#     ("Mike",80)
# ]

# print(students[1])

# # print(sorted(students, key="Jane"))

# print(sorted(students, key=lambda x: x[0]))

# def outer():
#     def inner():
#         print("Inside")

#     inner()

# outer()

# def power(x, y):
#     def multiply(a=x, b=y):
#         for i in range(1, b):
#             a *= x
#         return a
#     print(multiply())

# power(3, 3)

# def add(a: int, b: int) -> int:
#     return a+b

# print(add(5, 3))


# def greet(name):
#     return f"Hello {name}"

# def execute(func):
#     print(func("Victor"))
    
# execute(greet)


# #Asynchronous functions (async def and await)
# # In Python, asynchronous functions are declared with async def and called with await.

# import asyncio

# async def fetch_data():
#     print("Fetching data...")
#     await asyncio.sleep(10)
#     return "data"

# async def main():
#     result = await fetch_data()
#     print("Result:", result)

# print("Starting the event loop...")
# asyncio.run(main())

def absolute(num):
    num2 = str(num)
    if ("-" in num2):
        return int(num / -1)
    elif ("-" not in num2):
        return num
    
print(absolute(-9))
