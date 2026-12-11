1.
Packaging Calculator
A warehouse needs to pack items into boxes that hold a fixed number of items. Get the total number of items and the capacity of one box. Find the minimum number of boxes required.

items = int(input())
capacity = int(input())

if items % capacity == 0:
    boxes = items // capacity
else:
    boxes = (items // capacity) + 1

print(boxes)


Input
25
6

Output
5


2.

 Online Shopping Discount System
An online shopping application calculates discounts based on the customer's purchase amount. If the purchase amount is above ₹10,000, the customer receives a 20% discount. If it is between ₹5,000 and ₹10,000, the discount is 10%. If it is between ₹2,000 and ₹5,000, the discount is 5%. Otherwise, no discount is provided.
Write a program to calculate the discount amount and final bill.


amount=int(input("Enter the purchase Amount"))
if amount>10000:
    dis=(amount*20/100)
    tot=amount-dis
    print("The Total amount of the purchase bill is :Rs",tot)
elif amount>5000 and amount<=1000:
    dis=(amount*10/100)
    tot=amount - dis
    print("The Total amount of the purchase bill is :Rs",tot)
elif amount >=2000 and amount <=5000:
    dis= amount*5/100
    tot= amount-dis
    print("The Total amount of the purchase bill is :Rs",tot)
else:
    print("No Discount,The Total amount of the purchase bill is :Rs",amount)




3.
Student Grade Calculation
A college evaluates students based on their total marks in five subjects. The grading system is:
90–100: Grade A
80–89: Grade B
70–79: Grade C
60–69: Grade D
50–59: Grade E
Below 50: Fail
Write a program to calculate the total, average, and grade of a student



m1=int(input())
m2=int(input())
m3=int(input())
m4=int(input())
m5=int(input())
tot=m1+m2+m3+m4+m5
avg=tot/5
if avg>=90 and avg <= 100:
    print("A grade")
elif avg>=80 and avg <= 89:
    print("B grade")
elif avg>=70 and avg <= 79:
    print("C grade")
elif avg>=60 and avg <= 69:
    print("D grade")
elif avg>=50 and avg <= 59:
    print("E grade")
else:
    print("FAIL")



4.
Problem Statement
An electricity board calculates the electricity bill based on the number of units consumed by a customer.

The billing rates are given below:

First 100 units: ₹2 per unit.
101–200 units: ₹3 per unit.
201–300 units: ₹5 per unit.
Above 300 units: ₹7 per unit

Input
250

Output
Electricity Bill: Rs.750


units=int(input())
if units <= 100:
  total_bill=units*2
elif(101 <=units<= 200):
  total_bill=(100*2)+(units-100)*3
elif(201<= units<= 300):
  total_bill=(100*2)+(100*3)+(units-200)*5
else:
  total_bill=(100*2)+(100*3)+(100*5)+(units-300)*7
print(f"Electricity Bill: Rs. {total_bill}")



5.

A cinema provides ticket discounts based on the customer's age.

The discount percentages are given below:

Below 12 years: 50% discount.
12–25 years: 20% discount.
26–59 years: No discount.
60 years and above: 30% discount.
Write a Python program to calculate the discount amount and final ticket price based on the customer's age and ticket cost.



PYTHON CODE:

age=int(input())
tic_cost=int(input())
if age<12:
  dis=tic_cost*0.50
elif age >=12 and age<=25:
  dis=tic_cost*0.2
elif age>=26 and age<=59:
  dis=0
else:
  dis=tic_cost*0.3
print(f"Discount: Rs. {dis:.1f}")
cost=tic_cost-dis
print(f"Final Ticket Price: Rs. {cost:.1f}")



Input
30
600

Output

Discount: Rs. 0.0
Final Ticket Price: Rs. 600.0

6.
Problem Statement
A calendar application needs to identify whether a given year is a leap year.
A year is considered a leap year if:

It is divisible by 400, OR
It is divisible by 4 but not divisible by 100.
Write a Python program to determine whether the given year is a leap year or not.

PYTHON CODE:
year=int(input())
if year>0:
  if year%400==0 or year%4==0 and year%100!=0:
    print("Leap Year")
  else:
    print("Not a Leap Year")


Input
2024

Output
Leap Year


7.
Problem Statement
A traffic management system receives a signal color as input and displays the appropriate instruction to the vehicles.

The traffic signal instructions are given below:

Red: Vehicles must stop.
Yellow: Vehicles must get ready.
Green: Vehicles can move.
Any other input: Invalid signal.
Write a Python program to display the appropriate instruction based on the given traffic signal color.


signal=input()
if signal=="Red":
  print("Stop")
elif signal=="Yellow":
  print("Get Ready")
elif signal=="Green":
  print("Go")
else:
  print("Invalid signal")


Input
green

Output
Invalid signal


8.

Problem Statement
A company determines an employee's attendance status based on the percentage of attendance.

The attendance categories are given below:

95%–100%: Excellent Attendance.
85%–94%: Good Attendance.
75%–84%: Eligible for Examination.
Below 75%: Not Eligible.
Write a Python program to calculate the attendance percentage and display the corresponding attendance status.


workday=int(input())
present=int(input())
days=(present/workday)*100
print(f"Attendance Percentage: {days:.2f}%")
if days>=95 and days<=100:
  print("Excellent Attendance")
elif days>=85 and days<=94:
  print("Good Attendance")
elif days>=75 and days<=84:
  print("Eligible for Examination")
else:
  print("Not Eligible")


Input
100
96


Output
Attendance Percentage: 96.00%
Excellent Attendance



9.
Problem Statement
A bank provides different annual interest rates based on the deposit amount.

The interest rates are given below:

Above ₹5,00,000: 8% interest.
₹2,00,000–₹5,00,000: 6% interest.
₹50,000–₹1,99,999: 4% interest.
Below ₹50,000: 2% interest.
Write a Python program to calculate the annual interest and maturity amount based on the deposit amount.

PYTHON CODE:

deposit_amount = float(input())
if deposit_amount > 500000:
    rate = 8
elif deposit_amount >= 200000:
    rate = 6
elif deposit_amount >= 50000:
    rate = 4
else:
    rate = 2
annual_interest = (deposit_amount * rate) / 100
maturity_amount = deposit_amount + annual_interest
print(f"Annual Interest: Rs. {annual_interest:.2f}")
print(f"Maturity Amount: Rs. {maturity_amount:.2f}")


Input
600000


Output
Annual Interest: Rs. 48000.00
Maturity Amount: Rs. 648000.00


10.

Problem Statement:

Write a Python program to count the total number of digits in a given integer without converting the number into a string. The program should handle both positive and negative integers.

Input Format:

A single integer N.
Output Format:

Print the total number of digits in the given integer.
Do not count the negative sign as a digit.

PYTHON CODE:

a=abs(int(input()))

count=0
if a==0:
  print("1")
else:
  while a>0:
    a=a%10
    count=count+1
  print(count)
    

Input :
90876
Output :
5



11.

Problem Statement:

Given an integer N, write a Python program to calculate the sum of all even digits and the sum of all odd digits separately. Print both sums.

Input Format:

A single integer N.
Output Format:

Print the sum of even digits.
Print the sum of odd digits.


PYTHON CODE:

num=abs(int(input()))
evensum=0
oddsum=0
while num>0:
  a=num%10
  if a%2==0:
    evensum+=a
  else :
    oddsum+=a
  num=num//10
print(f"Sum of even digits={evensum}")
print(f"Sum of odd digits={oddsum}")


Input:
583246

Output:
Sum of even digits=20
Sum of odd digits=8


12.

Problem Statement:

Given an integer N, write a Python program to find the smallest digit present in the given number.
Input Format:

A single integer N.
Output Format:

Print the smallest digit in the given number.

PYTHON CODE:

num=abs(int(input()))
small=10
ll=0
while num>0:
  digit=num%10
  if digit<small:
    small=digit
  num=num//10
print(small)

Input:
583925

Output:
2

13.

Problem Statement:

Given an integer N, write a Python program to find the second-largest distinct digit in the given number. If the number contains fewer than two distinct digits, print -1.

Input Format:

A single integer N.
Output Format:

Print the second-largest distinct digit in the given number.
If a second-largest distinct digit does not exist, print -1.

PYTHON CODE:

num=abs(int(input()))
maxi=second_large=-1
if num==0:
  print("-1")
else:
  while num>0:
    digit=num%10
    if digit>maxi:
      second_large=maxi
      maxi=digit
    elif digit<maxi and digit>second_large:
      second_large=digit
    num=num//10
  print(second_large)

Input:
583925

Output:
8

14.

Problem Statement:

Given an integer N, write a Python program to reverse its digits using a loop. The program should handle both positive and negative integers.

Input Format
A single integer N.

Output Format
Print the reversed integer.

Python Code:

num=int(input())
sign=1
reverse=0
if num<0:
  sign=-1
num=abs(num)
while num>0:
  digit=num%10
  reverse=reverse*10+digit
  num=num//10
print(sign*reverse)

Input:
12345

Output:
54321

Input: 
-1200

Output:
-21


15.

Given a non-negative integer, determine whether it is an Armstrong number. An Armstrong number is equal to the sum of its digits, each raised to the power of the number of digits.

Print Armstrong Number if it is an Armstrong number; otherwise, print Not Armstrong Number.

Sample Input

9474
Sample Output

Armstrong Number

PYTHON CODE:

a=abs(int(input()))
temp=a
wh=temp
count=0
digit=0
rev=0
while wh>0:
  wh=wh//10
  count=count+1
while a>0:
  digit=a%10
  rev=rev+digit**count
  a=a//10
if rev==temp:
  print("Armstrong Number")
else:
  print("Not Armstrong Number")
  
Input:
123


Output:
Not Armstrong Number

16.

Given a positive integer N, find how many positive factors (divisors) it has. A factor is a positive integer that divides N exactly, with no remainder. Count N itself and 1 as factors.

Input Format
A single positive integer N.

Output Format
Print one integer: the number of positive factors of N.

PYTHON CODE:

num=abs(int(input()))
digit=0
count=0
i=1
while i<=num:
  if num%i==0:
    count=count+1
  i+=1
print(count)

Input
36

Output
9

17.

Given an integer n, determine whether it is a prime number. A prime number is an integer greater than 1 that has exactly two positive divisors: 1 and itself. Check divisibility using a loop.

Print Prime Number if n is prime; otherwise, print Not Prime Number.

Input Format
A single integer n.

Output Format
Print one of the two required messages: Prime Number or Not Prime Number.

PYTHON CODE:

a=int(input())
count=0
i=1
if a>1:
  while i<=a:
    if  a%i==0:
      count=count+1
    i=i+1
  if count<=2:
    print("Prime Number")
  else:
    print("Not Prime Number")
else:
  print("Not Prime Number")

Input:
-7

Output:
Not Prime Number

18.
Given two positive integers, find and print their Greatest Common Divisor (GCD). The GCD is the largest positive integer that divides both numbers without leaving a remainder.

Input format: One line containing two positive integers A and B, separated by a space.

Output format: Print one integer: the GCD of A and B.

PYTHON CODE:

n1,n2=map(int,input().split())
gcd=0
for i in range(1,min(n1,n2)+1):
  if n1%i==0 and n2%i==0:
    gcd=i
print(gcd)

Input:
7 13

Output:
1

19.
Given a non-negative integer, calculate the sum of the factorials of its digits. The factorial of a digit d is the product of all positive integers from 1 to d; by definition, 0! = 1.

For example, for 145, the sum is 1! + 4! + 5! = 1 + 24 + 120 = 145.

Input
A single non-negative integer N (0 ≤ N ≤ 10^18).

Output
Print one integer: the sum of the factorials of all digits in N.

PYTHON CODE:
num=int(input())
if num==0:
  print(1)
else:
  sum_num=0
  while num>0:
    digit=num%10
    fact=1
    for i in range(1,digit+1):
      fact=fact*i
    sum_num=fact+sum_num
    num=num//10
  
print(sum_num)

Input:
10

Output:
2

20.   PALINDROME
        1

s=input().lower()
rev=""
for ch in s:
  rev=ch+rev
if rev==s:
  print("Palindrome")
else:
  print("Not a Palindrome")


      2
s=input().lower()
start=0
end=len(s)-1
k=True
while start<=end:
  if s[start]!=s[end]:
    k=False
    break
  start=start+1
  end=end-1
if k:
  print("Palindrome")
else:
  print("Not a Palindrome")

21.
Python Quotes

Create and display three strings: one enclosed in single quotes, one in double quotes, and one in triple quotes. The triple-quoted string should contain two lines. No input is required.

Python code:

print('Welcome to Python')
print("Python Programming")
print("""Python is easy to learn.""")
print("""It is a beginner-friendly language.""")

OUTPUT:
Welcome to Python
Python Programming
Python is easy to learn.
It is a beginner-friendly language.

22.  
String Length

Problem Statement
    
Given a string, find its length without using the len() function. Count every character, including spaces and symbols. You may use a loop and a counter.

A minus sign is just another character. For example, the string -123 has length 4.

Input Format
A single line containing a non-empty string. It may contain spaces, digits, or symbols.

Output Format
Print one integer: the number of characters in the string.

PYTHON CODE:
string=input()
count=0
for c in string:
  count+=1
print(count)
Input 
hello

Output 
5

23.
String Indexing
Problem 
Given a non-empty string, print its first, middle, and last characters in that order. Use indexing to access the characters.

For the middle character, use index length // 2. This selects the right-middle character when the string has an even number of characters.

Input Format
A single non-empty string containing no spaces.

Output Format
Print the first, middle, and last characters separated by spaces.

Python code:
string=input()
a=len(string)//2
b=len(string)
print(string[0],string[a],string[b-1],string[0:a])

Input 
hello

Output 
h l o

24.
String Reverse

Problem Statement
Given a string, produce the same string with its characters in the opposite order.

Input Format
A single line containing a non-empty string with no spaces.

Output Format
Print the string with its characters in the opposite order.

PYTHON CODE:
string=input()
print(string[::-1])

Input 
hello

Output 
olleh

25.
Reverse String without using any inbuild concepts

Problem Statement
Given a string, print its characters in reverse order. For example, hello becomes olleh.

Important: Do not use slicing or any built-in reverse function. You can solve the problem by visiting the characters from the last position to the first and adding each character to the result.

Input Format
A single string containing English letters and digits, with no spaces.

Output Format
Print the string in reverse order.

PYTHON CODE:
string=input()
s1=len(string)
for i in range(s1-1,-1,-1):
  print(string[i],end="")
  
Input
hello

Output
olleh

26.
Step Slicing

Problem
Given a string and a non-zero step value, print the characters selected by moving through the string in steps of that size.

For a positive step, begin at the first character and move toward the end. For a negative step, begin at the last character and move toward the beginning. If the step is greater than the string length, only the starting character is selected.

Input Format
The first line contains an integer T, the number of test cases.
Each of the next T lines contains a string S and a non-zero integer K, separated by a space.
Output Format
For each test case, print the selected characters on a separate line.

PYTHON CODE:
a=int(input())
for i in range(1,a+1):
  string,num=input().split()
  num=int(num)
  print(string[::num])

Input 
3
python 1
notebook -3
cat 5

Output 
python
kbo
c

27.
Vowels and Consonants count

Problem Statement
Given a line of text, count how many English vowels and consonants it contains. Treat uppercase and lowercase letters the same. The vowels are a, e, i, o, u; every other English letter is a consonant. Ignore spaces, digits, and punctuation.

Input Format
A single line containing text.

Output Format
Print two integers sepa

PYTHON CODE:
a=input()
a=a.lower()
a1=len(a)
count=0
c=0
for i in range(0,a1):
  if a[i]=='a' or a[i]=='e'or a[i]=='i'or a[i]=='o' or a[i]=='u':
    count=count+1
  else:
    if a[i].isalpha():
      c=c+1
print(count,c)    

Input
AEIOU 123

Output
5 0

28.
Character Counter

Problem Statement
Given a line of text, count its uppercase letters, lowercase letters, digits, and special characters.

A special character is any character that is not an English letter or a digit. Spaces count as special characters.

Input Format
A single line containing the string to analyze. The line may contain spaces.

Output Format
Print four integers, each on a separate line, in this order:

Uppercase letters
Lowercase letters
Digits
Special characters

PYTHON CODE:
a=input()
a1=len(a)
count=0
c=0
s=0
h=0
for i in range(0,a1) :
  if a[i].isupper() :
    count=count+1
  elif a[i].islower() :
    c=c+1
  elif a[i].isdigit() :
    s=s+1
  else:
    h=h+1
    
print(count)
print(c)
print(s)
print(h)

29.
Case Converter

Given a line containing English letters and spaces, output the string in uppercase, lowercase, and title case, in that order.

For title case, capitalize the first letter of each space-separated word and make its remaining letters lowercase. Preserve the original spaces between words.

Input: One line containing at least one English letter and zero or more spaces.

Output: Three lines: the uppercase string, the lowercase string, and the title-case string.

PYTHON CODE:
string=input()
print(string.upper())
print(string.lower())
print(string.title())

Input:
Hello WORLD

Output:
HELLO WORLD
hello world
Hello World

30.
Character Replace

Problem Statement
Given a string and two characters, replace every occurrence of the first character with the second character. Print the resulting string.

Input Format
Line 1: A string containing only lowercase English letters.
Line 2: The character to replace.
Line 3: The replacement character.
Output Format
Print the updated string.

PYTHON CODE:
a=input()
a1=input()
a2=input()
print(a.replace(a1,a2))

Input:
programming
g
x

Output 
proxramminx
31.
Character Count with using inbuild method

Problem Statement
Given a string and a character, determine how many times that character appears in the string. Count characters by examining the string one character at a time; do not use a built-in count() function. The comparison is case-sensitive.

Input Format
The first line contains a non-empty string. It may contain spaces.
The second line contains one non-whitespace character to search for.
Output Format
Print one integer: the number of times the given character appears in the string.

PYTHON CODE:
a=input()
char=input()
count=0
for i in range (0,len(a)):
  if a[i]==char:
    count=count+1
print(count)

Input 
hello world
l

Output 
3

32.Substring Search

Problem Statement
Given two non-empty strings, text and pattern, determine whether pattern appears as a consecutive sequence of characters in text. Do not use the in operator or a built-in substring search function.

Input Format
The first line contains the string text.
The second line contains the string pattern.

Output Format
Print YES if pattern appears in text; otherwise, print NO.

PYTHON CODE:
text=input()
pattern=input()
found=False
for index in range(len(text)-len(pattern)+1):
  if text[index:index+len(pattern)]==pattern:
    found=True
    break
if found:
  print("YES")
else:
  print("NO")
Input 
banana
band

Output 
NO

33.
String Equality

Problem Statement
Given two strings, determine whether they are exactly equal. The comparison is case-sensitive: strings are equal only if they have the same length and the same character at every position.

Input Format
The input consists of two lines. Each line contains one string.

Output Format
Print Equal if the strings are equal; otherwise, print Not Equal.

PYTHON CODE:
a1=input()
a2=input()
if a1==a2:
  print("Equal")
else:
  print("Not Equal")
    
Input:
Hello
hello

Output: 
Not Equal

34.
ASCII Converter

Problem Statement
Given several test cases, convert strings into their ASCII values or convert ASCII values back into characters. Use the equivalent of ord() to find a character’s ASCII value and chr() to convert an ASCII value into a character.

Each test case has one of two operations:

ENCODE: Print the ASCII value of each character in the given string, separated by spaces.
DECODE: Convert the given ASCII values into characters and print the resulting string.
Input Format
The first line contains an integer T, the number of test cases. Each test case consists of two lines:

An operation: ENCODE or DECODE.
For ENCODE, a string. For DECODE, space-separated ASCII values.
Output Format
Print one result per test case on its own line. For ENCODE, print space-separated ASCII values. For DECODE, print the resulting string.

PYTHON CODE:
num=int(input())
for i in range(1,num+1):
  operation=input()
  if operation=="ENCODE":
    string=input()
    for k in string:
      print(ord(k),end=" ")
  else:
    asciii=list(map(int,input().split()))
    for j in asciii:
      print(chr(j),end="")
  print()

INPUT:
5
ENCODE
Hello
DECODE
65 66 67
ENCODE
A z!
DECODE
32 48 126
ENCODE
Python

OUTPUT:
72 101 108 108 111
ABC
65 32 122 33
 0~
80 121 116 104 111 110

35.
Trim Spaces

Problem statement
Given one line of text, remove all ordinary space characters ( ) from the beginning and end of the line. Do not remove or change spaces between words. Do not use strip() or equivalent trimming functions.

Input format
One line of text. It may contain spaces at the beginning or end.

Output format
Print the line after removing its leading and trailing spaces. If the line contains only spaces, print an empty line.

PYTHON CODE:
s = input()
start = 0
end = len(s) - 1
while start < len(s) and s[start] == ' ':
    start += 1
while end >= start and s[end] == ' ':
    end -= 1
result = ""
for i in range(start, end + 1):
    result += s[i]
print(result)
INPUT:
     hello world     

OUTPUT:
hello world


