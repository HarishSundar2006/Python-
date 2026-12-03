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

1. Online Shopping Discount System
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

OUTPUT/INPUT:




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



    
