message = "happynewyear"

print(len(message))
name = "dinesh's money"
name1 = '"dinesh"'

input_str = "automation"   --> to reverse a string
print(list(reversed(input_str)))  -->  o/p - ['n', 'o', 'i', 't', 'a', 'm', 'o', 't', 'u', 'a']
or print(input_str[::-1])          --> o/p - noitamotua

voul=['a','e','i','o','u']  --> to reverse a list
voul.reverse()
print(voul)                       --> o/p - ['u', 'o', 'i', 'e', 'a']

#-------functions and method------

#used to perform a specified task
message= "hi"
name=" welcome dk"
print(name.upper()) ---#here .upper is method basically invoking a mathod
print(name.lower())
print(name.find("dk"))  --> use to find the index of the latter if noting found it will return -1
print(len(name))
print(name.count("d"))  --> use to count the latter if noting it will return 0
print(name.replace("d", "a")
print(name.isalpha())
print(name.isdigit())

text = "   hello world   "

print(f"'{text.strip()}'")   # Output: 'hello world'
print(f"'{text.lstrip()}'")  # Output: 'hello world   '
print(f"'{text.rstrip()}'")  # Output: '   hello world'
      
function - we can call directly 
methon we need to invoking method using . opperater

#multipul assinment
name,age,dob = "dk",24,2000
print(dob)
like = dislike = 100
print(like)

otp = 87492320
print(type(otp))
print("your otp is"+str(otp))

count = "10"
print(int(count)+1)
count1 = "10.1"                                => here we have 10.1 so we can't directly chnage to int we need to first change into  float
print(int(float(count1))+2)
-----------------------------------------------------------------

we can print the num in this way also without casting or concertinaing

name=input()
score=int(input())
department=input()

print("my name is", name)
print("my score is", score/10 ,"/10")
print("my department is", department)

#---------math functions---------------
a=5.5
print(round(a))--o/t 6
a=-5
print(abs(a))--o/t 5 absolut value, if its a=5 means it return 5 only 

print(pow(a, 3))
or
a**3

print(math.factorial(12))

a=3
b=4
print(max(a,b))
print(min(a,b))

import math
a=1
print(math.ceil(a)) --it's round with the next num
print(math.floor(a))  -- it's round with the previous number

a=4.4
print(math.factorial(7))
print(a%2)

print(math.log2(a))

# To find a given number is a perfect square are not

number = 14
is_square = False

for i in range(1, number + 1):
    if i * i == number:
        is_square = True


if is_square:
    print(f"{number} is a perfect square")
else:
    print(f"{number} is NOT a perfect square")

or

import math

number = 14
sqrt = math.isqrt(number)  # returns integer square root

if sqrt * sqrt == number:
    print(f"{number} is a perfect square")
else:
    print(f"{number} is NOT a perfect square")

---------------------------

# The square numbers for the integers from 1 to 20 are
print([i**2 for i in range(1,21)])

-------------------------------------------------------

height = float(input("What's your heigt : "))   # in python all input consider as a string so we need to type cast
height_inches = "{:.2f}".format(height/2.54)     #to format
print(type(height))
print("you are "+str(height)+"cm")
print("you are "+ height_inches + " inches tall")


name = input("enter your name : ")
email = input("enter your email id : ")
num = input("enter your phone num : ")
print("*" * 50)
print("name :"+name)
print("email :"+email)
print("phone numbe :"+num)
print("*" * 50)


-------------------membership testing---------------------

masala_spices = ("cardamom", "cloves", "cinnamon")

print(f"Is cinnamon in masala spices ? : {'cinnamon' in masala_spices}")


# 1. List
nums = [1, 2, 3]
print(2 in nums)          # True

# 2. Tuple
colors = ("red", "blue")
print("green" not in colors) # True

# 3. String (checks substring)
text = "python"
print("py" in text)       # True

# 4. Set (fastest lookup)
ids = {101, 102, 103}
print(102 in ids)         # True

# 5. Dictionary (checks keys by default)
data = {"a": 1, "b": 2}
print("a" in data)        # True
print(1 in data.values()) # True (to check values)
