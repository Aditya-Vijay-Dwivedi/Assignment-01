Name- Aditya Vijay Dwivedi
En. Roll- 0157EC231003


SIMPLE IF-ELSE
  
#Write a program to check whether a number is positive, negative, or zero.
n= int(input("Enter Number you want to check: "))
if n<0:
    print("Negative")
elif n==0:
    print("No. Is 0")
else:
    print("Positive")


#Write a program to check whether a number is even or odd.
n= int(input("Enter Number you Want to check: "))
if n%2==0:
    print(f"{n} is Even No.")
else:
    print(f"{n} is Odd No.")



#Write a program to check if a given year is a leap year or not.
year= int(input("Enter the Year you Want to check: "))
if year%4==0:
    if year%100==0:
        if year%400==0:
            print(f" {year} is a Leap year.")
        else:
            print(f"{year} is not a Leap year")
    else:
        print(f" {year} is a Leap year.")
else:
    print(f"{year} is not a Leap year")



#Write a program to find the greatest of two numbers.
a= int(input("Enter the first no: "))
b= int(input("Enter the Second no: "))

if a>b:
    print(f"{a} is greater than {b}")
elif a<b:
    print(f"{b} is greater than {a}")
else: 
    print("They are equal")



#Write a program to check whether a person is eligible to vote (age >= 18).
age= int(input("Enter your Age: "))

if age >=18:
         print("You are eligible to vote")
else:
    print("You are not elogible to Vote")



#Write a program to check whether a given character is a vowel or consonant.
char= input("Enter the character: ")
vowels= ["a", "e", "i", "o", "u"]
if char.lower() in vowels:
    print(f"{char} is a vowel.")
else:
    print(f"{char} is a consonant.")



#Write a program to check if a number is divisible by 5.
num= int(input("Enter the No. : "))
if num%5==0:
    print(f"{num} is divisible by 5.")
else:
    print(f"{num} is not divisible by 5.")


#Write a program to determine whether a given number is a single-digit, two-digit, or more than two-digit number.
num= int(input("Enter the Number: "))
if num<10:
    print(f"{num} is single digit")
elif num>=10 and num<100:
    print(f"{num} is a double digit no.")
elif num>=100:
    print(f"{num} is a triple digit no.")


#Write a program to check whether a student has passed or failed (passing marks = 40).
marks= int(input("Enter Your Marks: "))

if marks >= 40 and marks<100:
    print("Congrats! you pass")
elif marks<40:
    print("Better Luck Next Time")
else:
    print("Please enter valid Marks")
    


#Write a program to find whether the entered number is a multiple of both 3 and 7.
a= int(input("Enter the Number: "))
if a%7==0 and a%3==0:
    print(f"{a} is divisible by 3 and 7.")
elif a%7==0:
    print(f"{a} is divisible by 7 but not by 3.")
elif a%3==0:
    print(f"{a} is divisible by 3 but not by 7.")
else:
    print(f"{a} is not divisible by 3 and 7.")

__________________________________________________________________________________________________________________________________________

NESTED AND LADDDER IF-ELSE



#Write a program to find the greatest among three numbers
a= int(input("Enter First No.: "))
b= int(input("Enter Second No.: "))
c= int(input("Enter Third No.: "))

if a > b and a >c :
    print(f"{a} is the greatest.")
elif b> a and b > c:
    print(f"{b} is the greatest.")
elif c> a and c> b:
    print(f"{c} is the greatest.")
else:
    print("They are equal.")



#Write a program to classify a person based on age: Child (<13), Teenager (13-19), Adult (20-59), Senior (60+).
age= int(input("Enter your age: "))

if age< 13:
    print("You are a child.")
elif age>=13 and age<=19:
    print("You are a teenager.")
elif age>19 and age<=59:
    print("You are an adult.")
else:
    print("You are a Senior Citizen")


"""Write a program to assign grades based on marks:

90-100: A,
75-89: B,
50-74: C,
35-49: D,
<35: Fail."""
marks= int(input("Please Enter Your Marks: "))

if marks>=90 and marks<=100:
    print("You got an A.")
elif marks>=75 and marks<=89:
    print("You got a B.")
elif marks>=50 and marks <=74:
    print("You got a C.")
elif marks>=35 and marks<=49:
    print("You got a D. ")
else:
    print("You Failed.")


#Write a program to check the type of triangle (equilateral, isosceles, or scalene) based on sides.

a= int(input("Enter the First Side of Triangle: "))
b= int(input("Enter the Second Side of Triangle: "))
c= int(input("Enter the Third Side of Triangle: "))

if a==b==c:
    print("It is an Equilateral Triangle.")
elif (a==b and b!=c) or (a==c and b!=c) or (b==c and a!=c):
    print("It is an Isocelese Triangle. ")
else:
    print("It is a Scalene Triangle.")




#Write a program to check if a character is uppercase, lowercase, digit, or special symbol.
char= input("Enter the character.")
upp= ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
low= ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
spec= "!@#$%^&*()_+-=:<>?,./|![]{}"
digit= "1234567890"

if char in upp:
    print("Upper Case")
elif char in low:
    print("Lower Case")
elif char in spec:
    print("Special Character")
elif char in digit:
    print("Digit")




"""Write a program to calculate electricity bill based on units:

Up to 100 units: ₹5 per unit,
101–200 units: ₹7 per unit,
Above 200 units: ₹10 per unit.
"""
a= int(input("Enter Your Bill: "))

if a <=100:
    bill= a*5
    print(bill)
elif a>100 and a<=200:
    bill= 100*5
    a= a-100
    bill= bill+ a*7
    print(bill)
else:
    bill= 100*5
    bill+= 100*7
    a= a-200
    bill+= a*10
    print(bill)


#Write a program to determine the largest of four numbers using nested if.
a= int(input("Enter First No: "))
b= int(input("Enter Second No: "))
c= int(input("Enter Third No: "))
d= int(input("Enter Fourth No: "))

if a>b:
    if a>c:
        if a>d:
            print(f"{a} is greatest")
        else: 
            print(f"{d} is greatest")
    else:
        if c>d:
            print(f"{c} is greatest")
        else:
            print(f"{d} is greatest")
else:
    if b>c:
        if b>d:
            print(f"{b} is greatest")
        else:
            print(f"{d} is greatest")
    else:
        if c>d:
            print(f"{c} is greatest")
        else:
            print(f"{d} is greatest")




#Write a program to check if a given year is a century year and also a leap year.

year= int(input("Enter the Year you Want to check: "))
if year%100==0:
    if year%400==0:
        print(f" {year} is Century and a Leap year.")
    else:
        print(f"{year} is a Century but not a Leap year.")
else:
    print(f" {year} is not a Century.")



#Write a program to classify BMI value: Underweight (<18.5), Normal (18.5-24.9), Overweight (25-29.9),Obese (30+).
weight= float(input("Enter Your Weight in decimal: "))
height= int(input("Enter your Height in cm: "))

bmi= (weight/(height**2)) * 10000

if bmi<18.5:
    print(f"Your Bmi is {bmi},You are under weight")
elif bmi>=18.5 and bmi<=24.9:
    print(f"Your Bmi is {bmi},You are normal")
elif bmi>=25 and bmi<=29.9:
    print(f"Your Bmi is {bmi},You are Over weight")
else:
    print(f"Your Bmi is {bmi},You are Obese")



#Write a program to display the smallest number among three using nested if.
a= int(input("Enter First No: "))
b= int(input("Enter Second No: "))
c= int(input("Enter Third No: "))

if a>b:
    if b>c:
        print(f"{c} is the smallest.")
    else:
        print(f"{b} is the smallest.")
else:
    if a>c:
        print(f"{c} is the smallest.")
    else:
        print(f"{a} is the smallest.")

__________________________________________________________________________________________________________________________________________


FOR LOOP


'''Write a program using a for loop to print all Armstrong numbers between 100 and 999. (Armstrong number:
sum of cubes of digits equals the number itself. Example: 153 => 13+53+33 = 153).'''
li=[]

for number in range(100,999):
    num= str(number)
    a=0
    for n in num:
        n= int(n)
        a= a + n**3
    if str(a)==num:
        li.append(num)
print(li)



#Write a program to generate and display the first n prime numbers using a for loop.
num= int(input("Enter the no of prime no. you want: "))

prime= True
li= [2]
for i in range(2,100000):
    if i in li:
        continue
    elif len(li)==num:
        break
    for n in li:
        if i%n==0:
            break
    else:
        li.append(i)

print(li)



#Write a program to display all numbers from 1 to 500 that are divisible by 3, but the sum of their digits should not exceed 10.
li=[]
for n in range(1,501):
    if n%3==0:
        n= str(n)
        a=0
        for i in n:
            a=a+int(i)
        if a<=10:
            li.append(int(n))
print(li)


'''Write a program using a for loop to print a pyramid of stars (*) of height n. Example for n=4:

*
***
*****
*******
'''
n= int(input("Enter the height of pyramid: "))
for i in range(1, n + 1):
    print(" "*(n-i), end="")
    print('*'*((2*i) -1))



#Write a program to accept a string and check whether it is a pangram (contains all 26 alphabets at least once) using a for loop.

sentence= input("Enter to check if it is a panagram: ")
alp= "abcdefghijklamnopqrstuvwxyz"
for char in alp:
    if char not in sentence:
        print("Not a Panagram")
        break
else:
    print("Panagram")


'''Write a program using a for loop to print all twin primes between 1 and 100. (Twin primes: pairs of prime
numbers with a difference of 2, e.g., (3,5), (11,13)).'''

prime= True
li= [2]
for i in range(2,100):
    if i in li:
        continue
    for n in li:
        if i%n==0:
            break
    else:
        li.append(i)
result=[]
for n in range(len(li)-1):
    if li[n+1]-li[n]==2:
        result.append((li[n],li[n+1]))
print(result)


'''Write a program that accepts a number from the user and prints whether it is a Harshad number (number
divisible by the sum of its digits) using a for loop. '''

num= int(input("Enter The No. You want to check: "))
sm=0
for i in str(num):
    i= int(i)
    sm+= i

if num%sm==0:
    print("It is a Harshad Number.")
else:
    print("It is not a Harshad Number.")



#Write a program to generate Pascal’s Triangle up to n rows using a for loop.
from math import factorial
 
rows = int(input("Please enter the number of rows:"))
for i in range(rows):
    for j in range(rows-i+1):
 
# Leaving spaces on the left side.

        print(end="  ")
 
    for j in range(i+1):
 
# nCr formula ====> nCr = n!/((n-r)!*r!)
        print(factorial(i)//(factorial(j)*factorial(i-j)), end="  ")
 
# for printing a new line
    print()
    
    


'''Write a program using a for loop to display the sum of the series:
12 + 22 + 32 + ... + n2'''

n= int(input("Enter the Number: "))
sq= 0
for i in range(1, n+1):
    if i<n:
        print(f"{i}^2+", end= " ")
    else:
        print(f"{i}^2", end=" ")
    sq+= i**2

else:
    print(f" = {sq}")


"""Write a program that accepts a number from the user and prints whether it is a Strong number (sum of
factorials of digits = number itself) using a for loop. Example: 145 => 1! + 4! + 5! = 145."""
from math import factorial
n= int(input("Enter the Number: "))
sm=0

for i in str(n):
    i= int(i)
    sm+= factorial(i)

if sm==n:
    print("It is a Strong Number.")
else:
    print("It is not a Strong Number.")

__________________________________________________________________________________________________________________________________________

WHILE LOOP

"""Write a program using a while loop to find the reverse of a number and check if the reversed number is
prime. Example: Input = 73 → Reverse = 37 → Prime."""

n= input("Enter the Number: ")

s1 = ''
length = len(n) - 1
while length >= 0:
    s1 = s1 + n[length]
    length = length - 1

num= int(s1)
i = 2
is_prime = True
while i * i <= num:
    if num % i == 0:
        is_prime = False
        break
    i += 1
if is_prime:
    print(num, "is a prime number")
else:
    print(num, "is not a prime number")


"""Write a program that continues to accept numbers from the user until the sum of digits of all numbers
entered becomes greater than 100."""
n=0
while n<100:
    m= int(input("Enter a No. : "))
    print(f"{m}+{n}=", end=" ")
    n=n+m
    print(f"{n}")


"""Write a program using a while loop to check whether a number is a Duck number (a number containing zero
but not starting with zero, e.g., 202, 1203)."""
num= input("Enter a no: ")

length = 0
while length < len(num):
    if length== 0 and num[length]=="0":
        print("It is not a Duck Number.")
        break
    elif length!=0 and num[length]=="0":
        print("It is a Duck Number.")
        break
    length+=1
else:
    print("It is not a Duck Number.")


"""Write a program using a while loop to accept a number and check if it is a Happy number. (A number is
happy if repeatedly replacing it with the sum of squares of its digits eventually reaches 1). Example: 19 is a
happy number."""
n = int(input("Enter a number: "))
seen = set()   # to store previously seen numbers

while n != 1 and n not in seen:
    seen.add(n)
    sum_of_squares = 0
    
    # calculate sum of squares of digits
    temp = n
    while temp > 0:
        digit = temp % 10
        sum_of_squares += digit * digit
        temp //= 10
    
    n = sum_of_squares

if n == 1:
    print("Happy Number ")
else:
    print("Not a Happy Number ")
    


"""
Write a program using a while loop to find the largest prime factor of a given number.
"""
num= int(input("Enter the no.: "))

while num%2==0:
   prime_factor= 2
   num//=2

i=3
while i*i <=num:
   while num%i==0:
       prime_factor= i
       num//=i
   i+=1
if num>=3:
   prime_factor= num

print(prime_factor)


"""Write a program using a while loop to compute the sum of digits of a number until the result becomes a
single-digit number (Digital root). Example: 9875 => 9+8+7+5=29 => 2+9=11 => 1+1=2."""
num= int(input("Enter the no.: "))
while num >= 10:   
    sum_of_digits = 0
    temp = num
    
    while temp > 0:   
        digit = temp % 10
        sum_of_digits += digit
        temp //= 10
    
    num = sum_of_digits   

print("Digital root is:", num)


"""Write a program using a while loop to generate the Collatz sequence for a given number. (Rule: If n is even
=> n/2, if odd => 3n+1. Continue until n=1)."""

n = int(input("Enter a number: "))

print("Collatz sequence:")
print(n, end=" ")

while n != 1:
    if n % 2 == 0:   
        n = n // 2
    else:           
        n = 3 * n + 1
    print(n, end=" ")


""" Write a program using a while loop to accept a number and check whether it is a Kaprekar number.
(Kaprekar number: if square of the number can be split into two parts whose sum equals the number.
Example: 452=2025 => 20+25=45)."""

n = int(input("Enter a number: "))

sq= n**2
s= str(sq)
l= len(s)
a=1
kelp= False

while a<l:
    if s[:a]!= "":
        left= int(s[:a])
    else:
        left= 0
    if s[a:] !="":
        right= int(s[a:])
    else:
        right= 0

    if left+right== n:
        kelp= True
        break
    a+=1  
if kelp==True or n==1:
    print(f"{n} is a Kelpkar No.")
else:
    print(f"{n} is not a Kelpkar no.")


""" Write a program to simulate an ATM machine using a while loop where a user can:
• Check balance
• Deposit money
• Withdraw money (only if balance is sufficient)
• Exit
Continue until the user chooses to exit.
"""

on= True
bal= 2000
while on:
    task= input("What Do you Wanna do: \n Balance \n Deposite \n Withdraw \n Exit \n ").lower()
    if task== "balance":
        print(f"Your balance is : {bal}")
        a= input(" ")
    elif task== "deposite":
        amount= int(input(f"Please Deposite the amount: "))
        bal+=amount
    elif task== "withdraw":
        amount= int(input(f"Enter the Withdraw Amount: "))
        if amount<bal:
            bal-=amount
            print(f"You have succesfully withdrawn {amount}. \n Your account balance is {bal}.")
            a= input(" ")
        elif bal<amount:
            print(f"Insufficient account balance. \n Please check your account balance.")
            a= input(" ")
    elif task== "exit":
        print(f"Thankyou for visiting")
        break
    else:
        print("Enter a valid task from the list.")




