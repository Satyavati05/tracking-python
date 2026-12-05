# Sorting..Sorting means arranging data in a particular order.
# Sorting helps us: 1. Search efficiently using Binary Search. 2. Find minimum and maximum values easily. 3. identify duplicates and organise records. 4. Solve problems involving intervals, rankings, and ordering. sorted(), sort()

#sorted(),  sort()

# 1. Sorting an array. Problem statement: Given a list of integers, return the elements in ascending order.

def sortArr(nums):
    nums.sort()
    return nums

nums = [3,1,5,7,0]
print(sortArr(nums))

# 2. Implement Bubble Sort. Problem statement: Given an array of integers, sort it in ascending order using the Bubble Sort algorithm.
def bubbleSort(arr):
    n = len(arr)
    for i in range(n): #O(n*n),O(n^2) #O(1)
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

arr = [20,15,3,24,5]
print(bubbleSort(arr))

#Selection Sort

#Coding homework 1. Write a function that sorts a list in descending order without using sorted() or .sort(). 2. Implement Selection Sort in Python. 3. Optimise Bubble Sort using a swapped flag so it stops when no swaps occur.