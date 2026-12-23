import random

print("Hello World!", end=" ")
print("I will print on the same line.")

x = 10 #integer
y = "feet" #string
r = 3.14 #float
uu = 45j #complex number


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


string_one ='KICK THE '
string_two = 'BALL'
string_three = '34 '

combined_string = string_one + " " + string_two  #Concatenation of strings
print(combined_string)

repeatString = string_three * 3  #Repeating the string
repeatString2 = string_one * 3  #Repeating the string


print(repeatString)
print(repeatString2)
'''***IMPORTANT***
Concatenation of strings is done using the + operator.
Repeating strings is done using the * operator.
Concatenation only works with strings, while repeating works with strings and numbers.'''



birthYear = 1999
nameofMonth = "January"

yearAndMonth = str(birthYear)+ ' ' + nameofMonth
print(yearAndMonth)

#Python requires all elements to be strings before it can concatenate them
vehiclePart = "Engine"
vehicleNumber = 45

vehicleInfo = vehiclePart
vehicleInfo += ' ' + str(vehicleNumber)

print(vehicleInfo)


name = "William"
eyeColor = "blue"
hairTexture = "curly"
'''This is an example of string interpolation using f-strings in Python. The variables name, eyeColor, 
and hairTexture are inserted into the string using curly braces {}.'''



facialFeatures =f"My name is {name}. I have {eyeColor} eyes and {hairTexture} hair."


print(facialFeatures)

x = 10 #integer
y = "feet" #string
r = 3.14 #float
uu = 45j #complex number


print(f"the values are as follows: {x}, 'LeHuha', {uu}, 'YsfJ',{r}")

age1 = 30
age2 = 25
age3 = 35

randomAges =f"The ages of the three individuals are {age1}, {age2}, and {age3}."

print(randomAges)

#string slicing
myString = "Hello, World!"
print(myString[0:5])  # Prints "Hello"
print(myString[7:12])  # Prints "World"

# More slicing examples
print(myString[:5])  # Prints "Hello"
print(myString[7:])  # Prints "World!"
print(myString[-6:-1])  # Prints "World" PS: The end index is exclusive, so it stops before the last character.

# Also 
print(myString[-1])  # Prints "!" (last character)
print(myString[-5:-2])  # Prints " Wor" (from index -5 to -2)

"""There's also an optional 'STEP' parameter, which is used to specify the increment between each index in the slice.

Here's the syntax for that:

string[start:stop:step]

"""

print(myString[::4])  # Prints "Hoo!" (every 4th Character)
print(myString[::2])  # Prints "Hlo ol!" (every 2nd Character)
print(myString[::1])  # Prints "Hello, World!" (every 1st Character,same as the original string)

print(myString[::3]) # Prints "Hl r!" (3rd Character)


# A helpful trick you can do with the step parameter is to reverse a string by setting step to -1, 
# and leaving start and stop blank:

myStr = 'Hello world'
print(myStr[::-1])  # dlrow 


upperCase = myStr.upper() #Converts to UPPERCASE
print(upperCase)

lowerCase = myStr.lower() #Converts to lowercase
print(lowerCase)

spacedString = "  Some variable with whitespace and trailing newline   "
trimmedString = spacedString.strip() # Removes whitespace from the beginning and end of the string
print(spacedString)
print(trimmedString)

replaceString = myStr.replace("world","Warden") # Replaces "world" with "Warden"
print(myStr)
print(replaceString)

splitString = myStr.split() # Splits the string into a list of words (by default, it splits by whitespace)
print(splitString)


someList = ['I','love','eating','fruits']
joinedSomeList = ' '.join(someList) # Joins the list into a single string with spaces in between
print(joinedSomeList)

startsWith = myStr.startswith("Hello") # Checks if it starts with specified string
print(startsWith)

endsWith = myStr.endswith("world") # Checks if the string ends with the specified string
print(endsWith)

indexOf = myStr.find('world') # Returns the index of the first occurence of the specified string, or -1 if not found
print(indexOf)

indexOfNotFound = myStr.find('Python') # Returns -1 if not found
print(indexOfNotFound)


anotherString = "Hello, Future. Ursula sent me from the present."

countOf =anotherString.count('u') # Counts the nummber of times the specified string appears in the string (case-sensitive)
print(countOf)

capitalizedString = anotherString.capitalize() # Returns a new string with the first character capitalized and the other characters lowercased
print(capitalizedString)

isUpperCase = anotherString.isupper() # Returns True if the string contains at least one cased character and all cased characters are uppercase. Otherwise, it returns False
print(isUpperCase)

lowercase_string = 'lock in gng'
isLowerCase = lowercase_string.islower() # Returns True if the string contains at least one cased character and all cased characters are lowercase. Otherwise, it returns False
print(isLowerCase)

someString = 'huh ha is on the loose'
titledString = someString.title() # Returns a new string with the first letter of each word capitalized and the remaining letters lowercased
print(titledString)



