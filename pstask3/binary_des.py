
# Binary search: print the number of comparisons in descending order 

def binary_search(arr, key):
    start = 0
    end = len(arr) - 1
    pos = -1
    c = 0

    while start <= end:
        c = c+1
        mid = (start + end) // 2

        if arr[mid] == key:
            pos = mid
            break

        if arr[mid] > key:
            end = mid - 1

        else:
            start = mid + 1

    print("position",pos)
    print("comparisons",c)


arr = [90, 80, 60, 40, 20]

key = 40
binary_search(arr, key)