
# Given a list of integers, print the sum of numbers between two integers a and b. Assume a < b
# 	Input
# 	Array = [4, 1, 4, 8, 2, 4, 10, 1]
# 	a = 3
# 	b = 7
	
# 	Numbers between 3 and 7 are 4, 4, 4
# 	Answer is 4 + 4 + 4 = 12
# 	Output: 12 

def function(arr, a, b):
    sum = 0

    for i in arr:
        if i > a and i < b:
            sum = sum + i

    print(sum)


arr = [4, 1, 4, 8, 2, 4, 10, 1]
a = 3
b = 7

function(arr, a, b)