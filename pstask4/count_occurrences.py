def max_occurrences(arr):
    if len(arr) == 0:
        print("count_occurrences:",0)
    else:
        max_number = arr[0]
        count = 1
        
        for i in range(1, len(arr)):
            if arr[i] > max_number:
                max_number = arr[i]
                count = 1
            elif arr[i] == max_number:
                count += 1
                
        print("count_occurrences:",count)

max_occurrences([4, 5, 4, 7])
max_occurrences([2, 5, 2, 2, 15])