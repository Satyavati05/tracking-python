# Big-O Notation and Time Complexity...O(1),O(n),O(n^2),O(log n)
# O(1) - Constant Time Complexity: The execution time of the algorithm remains constant regardless of the input size. It does not depend on the number of elements in the input.
num = [10,20,30,40]
print(num[0])

# O(n) - Linear Time Complexity: The execution time of the algorithm grows linearly with the input size. It means that if the input size doubles, the execution time also doubles.
number = [1,2,3,4]
for i in number:
    for j in number:
        print(i,j)



# O(log n) - Logarithmic Time Complexity: The execution time of the algorithm grows logarithmically with the input size. It means that if the input size doubles, the execution time increases by a constant amount.
n = 100
i = 100
while i > 1:
    i = i // 2 #50,25,12,6,3,1
    print(i)

