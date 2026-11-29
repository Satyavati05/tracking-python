# Functions ;parameters, arguments, return ;find count of even numbers
# Parameters are the placeholder variables listed in a function's definition, while arguments are the actual values passed into the function when it is called

def square(num):
    return num *num

print(square(2)) #4
print(square(5)) #25

def add(a,b):
    return a + b
print(add(10,20)) #arguments ;30

#count of even numbers

def countEven(n):
    count = 0
    for i in n:
        if i % 2 == 0:
            count +=1
    return count
n = [3,5,2,4,7,6,8]  # 4
print(countEven(n)) #time complexity = O(n); s.c = O(1)

