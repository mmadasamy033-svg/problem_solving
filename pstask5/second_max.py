def second_largest(arr):
    first = float('-inf')
    second = float('-inf')

    for num in arr:
        if num > first:
            second = first
            first = num

        elif num > second and num != first:
            second = num

    return second


arr = [10, 50, 20, 40, 90, 40, 60]

result = second_largest(arr)
print(result)