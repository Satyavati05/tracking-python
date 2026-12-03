# Binary Search- an efficient searching algorithm that works on a sorted array. 
# Problem statement: (Binary Search) Given a sorted array of distinct integers nums and an integer target, return the index of the target if it exists. Otherwise, return -1.

def BinarySearch(nums, target):
    low = 0
    high = len(nums) - 1
    while low<=high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, ]
print(BinarySearch(arr, 7)) # 6
print(BinarySearch(arr, 0)) # -1
print(BinarySearch(arr, 3)) # 2
print(BinarySearch(arr, 10)) #-1
 # Time Complex----O(logn), Space Complx----O(1)