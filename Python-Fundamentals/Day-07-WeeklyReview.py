# Covered Topics Week1: variables,conditional statements, loops, strings, lists, functions. 
"""
Variable is basically a name which we use to store or refer to a value in a program.

Conditional statements are used to make decisions in a program baswd on whether a particular condition is true or false.

Loops are the programming concept allows us to execute a block of code repeatedly without writing the same instructions again and again. for (sequence/range of values) and while (repeatition depends on a condition)

Strings are the sequence of characters used within single or double quotation marks. Every character in a string  has a index

A list is a data structure use to store mutiple elements in one variable. They are ordered, mutable and allows to store duplicate values.

Functions are an important programming concepts because it helps us to write a reuseable and organised code. A function is a reuseable block of code that performs a specific task.
"""
# Maximum Subarray — Kadane's Algorithm
# Given an integer array, find the contiguous subarray that has maximum possible sum.
def maxSubarray(nums):
    current_sum = nums[0]
    maximum_sum = nums[0]

    for num in nums[1:]:
        current_sum = max(num,current_sum+num)
        maximum_sum = max(current_sum,maximum_sum)
    return maximum_sum
nums = [-2,1,-3,4,-1,2,-5,4] # 5
print(maxSubarray(nums)) # time complexity---O(n) # space complexity----O(1)
