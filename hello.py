"""
print("hello, motorsports!")
age=input("How old are you? ")
if int(age) < 18:
    print("You are too young to participate in motorsports.")
else:
    print("You are eligible to participate in motorsports!")
"""

"""
print("hello world")


c=input("Enter a number: ")
b=input("Enter another number: ")
c,b=b,c
print("After swapping: c =", c, "b =", b)
"""
"""
a=int(input("Enter a number: "))
b=int(input("Enter another number: "))
c=a+b
print("The sum is:", c)
"""
"""
a=int(input("Enter a number: "))
b=a*a
c=b*a
d=((b+c)/4)**2
print("The square is:", b)
print("The cube is:", c)
print("The fourth power is:", d)
"""
"""
p = float(input("Enter principal: "))
r = float(input("Enter rate: "))
t = float(input("Enter time in years: "))
si = (p * r * t) / 100
print("Simple interest =", si)
"""
"""
a=int(input("Enter a number: "))
b=int(input("Enter another number: "))
c=int(input("Enter another number: "))
d=(a+b+c)/3
print("The average is:", d)

"""
"""
a=int(input("Enter a km: "))
b=(5/18)*a
print("The speed in m/s is:", b)

"""
"""
n=int(input("Enter a number: "))
if(n%2!=0):
    print("The number is odd")
else:
    print("The number is even")

"""
"""
n=int(input("Enter a number: "))
if(n>0):
    print("The number is positive")
elif(n<0):
    print("The number is negative")
else:
    print("The number is zero")

"""
"""
a=int(input("Enter a: "))
b=int(input("Enter b: "))
if(a>b):
    print("The greater number is:", a)
else:
    print("The greater number is:", b)
"""
"""
a=int(input("Enter a: "))
b=int(input("Enter b: "))
c=int(input("Enter c: "))
if(a>b and a>c):
    print("The greater number is:", a)
elif(b>a and b>c):
    print("The greater number is:", b)
else:
    print("The greater number is:", c)    

"""
"""
year=int(input("Enter a year: "))
if(year%4==0 and year%100!=0 or year%400==0):
    print("The year is a leap year")
else:
    print("The year is not a leap year")
"""
"""
ch=input("Enter a character: ")
if(ch=='a' or ch=='e' or ch=='i' or ch=='o' or ch=='u'):
    print("The character is a vowel")
else:
    print("The character is not a vowel")
    """
"""
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")
if op == "+":
    print("Answer =", a + b)
elif op == "-":
    print("Answer =", a - b)
elif op == "*":
    print("Answer =", a * b)
elif op == "/" and b != 0:
    print("Answer =", a / b)
else:
    print("Invalid operator or division by zero")

    """
"""
cost = float(input("Enter cost price: "))
selling = float(input("Enter selling price: "))
if selling > cost:
    print("Profit =", selling - cost)
elif selling < cost:
    print("Loss =", cost - selling)
else:
    print("No profit, no loss")
"""
"""
marks = float(input("Enter marks out of 100: "))
if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
else:
    print("Grade F")
"""
"""
n=int(input("Enter a number: "))
for i in range(1,n+1):
    print(i)
    """

"""
n=int(input("Enter a number: "))
for i in range(1,n*n+1):
    n1=n*i
    print(n1)

    """
"""
 #Prime numbers in a range
start = int(input("Enter start: "))
end = int(input("Enter end: "))
for n in range(start, end + 1):
    if n > 1:
        prime = True
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                prime = False
                break
        if prime:
            print(n)
            """

"""
n = int(input("Enter a number: "))
temp = abs(n)
digits = len(str(temp))
total = 0
while temp > 0:
    digit = temp % 10
    total += digit ** digits
    temp //= 10
if n >= 0 and total == n:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
    """

"""
n = int(input("Enter rows: "))
for i in range(1, n + 1,2):
    print(" " * ((n - i) // 2) + "*" * i)
   
"""
"""
n = int(input("Enter rows: "))

for i in range(1, n + 1):
    print("* " * i)

for i in range(n - 1, 0, -1):
    print("* " * i)
"""
"""
n = int(input("Enter side size: "))
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
"""
"""
import numpy as np
import matplotlib.pyplot as plt
x = np.linspace(0, 2 * np.pi, 100)
y = np.sin(x)
plt.plot(x, y)
plt.xlabel("Angle (radians)")
plt.ylabel("Amplitude")
plt.title("Sine Wave")
plt.grid(True)
plt.show()
"""
"""
signal = [0.2, 0.8, -0.4, 1.0, -0.9, 0.5]
print("Maximum =", max(signal))
print("Minimum =", min(signal))
"""
"""
import numpy as np
x = np.linspace(0, 2 * np.pi, 100)
y = np.tan(x)
print("First 10 tangent values:", y[:10])
"""
"""
s = input("Enter a string: ")
print("Reverse =", s[::-1])
"""
"""
s = input("Enter a string: ").lower().replace(" ", "")
if s == s[::-1]:
    print("Palindrome")
else:
    print("Not palindrome")
    """

"""
s = input("Enter a sentence: ")
words = s.split()
print("Number of words =", len(words))
"""
"""
s = input("Enter a string: ")
print("Lowercase =", s.lower())
"""
"""
s = input("Enter a string: ")
print("Without spaces =", s.replace(" ", ""))
"""
"""
a = list(map(int, input("Enter numbers separated by spaces: ").split()))
print("Largest =", min(a))
"""
"""
a = list(map(int, input("Enter numbers separated by spaces: ").split()))
a.sort()
print("Sorted list =", a)
"""
"""
count = 9
while count > 0: 
    print(count) 
    count -= 1 
print("Liftoff!") 
"""
"""
# Integer list
a = [10, 20, 30, 40]
print("Integer list:", a)
# String list
names = ["Ram", "Priya", "John"]
print("String list:", names)

# Mixed list
b = [10, "Hello", 3.5, True]
print("Mixed list:", b)
# Empty list
c = []
print("Empty list:", c)
"""
"""
a=[10, 20, 30, 40]
a.append(50)
print("After appending 50:", a)
"""
"""
a=[10, 20, 30, 40]
a.insert(2, 25)
a.insert(4, 35)
print("After:", a)
"""
"""
n=int(input("Enter a number: "))
for n in range(1, n+1): 
    if n % 2 == 0: 
        continue        
    if n > 7: 
        break           
print(n) 
"""
nums = [10, 20, 30] 
print(nums[0])       
print(nums[-1])     
 
nums.append(40)     
nums.insert(1, 15)  
nums.remove(20)     
last = nums.pop()    
nums.extend([5, 6]) 
nums.sort()         
nums.reverse()     
print(len(nums), 15 in nums) 