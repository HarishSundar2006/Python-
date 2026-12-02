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
