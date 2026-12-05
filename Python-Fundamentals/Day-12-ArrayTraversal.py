# Array traversal means visiting each element of an array usually one by one, to perform an operation. #sum, count, max, min, etc. are some of the operations that can be performed on an array.

# 1. Given a list of integers, calculate and return the sum of all its elements.


# 2. Problem statement: Given an array of integers, find the second largest distinct element.If a second distinct largest element does not exist, return -1.
arr = [12, 35, 1, 10, 34, 1]
largest = float('-inf')
secLargest = float('-inf')
for n in arr:
    if n > largest:
        secLargest = largest
        largest = n
    elif largest > n > secLargest:
        secLargest = n

print(secLargest) # 12, O(n),O(1)