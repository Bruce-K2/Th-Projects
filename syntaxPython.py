import random

print("Hello World!", end=" ")
print("I will print on the same line.")

x = 10
y = "feet"

print("The type of x is:", type(x))
print("The type of y is:", type(y))
a,b,c = "red","green","blue"
print("The colors are:", a, b, c)
global m
m = "red in color"
def myfunc():
  
  m = "blue in color"

myfunc()
print("Python is " + m)
num1 = 3.90
num2 = 45
num3 = 56j

# Changing the types
num4 = int(num1) # float to int
num5 = float(num2) # int to float   
num6 = complex(num2) # int to complex

print(num1)
print(num2)
print(num3)

print('num4 is', num4, 'and its type is', type(num4))
print('num5 is', num5, 'and its type is', type(num5))
print('num6 is', num6, 'and its type is', type(num6))

print('A random number from the existenial cosmos will appear here and u want:',random.randrange(1, 10000))

someNum = 45
someLetter = "def"

print(type(someNum))
print(type(someLetter))


