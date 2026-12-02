# Linear Search

def linearSearch(number, target):
    for i in range(len(number)):
        if number[i] == target:
            return i
    return -1
number = [9,2,5,11,3,20,30,1] # O(1), O(n)
target = 0 #-1
print(linearSearch(number, target))