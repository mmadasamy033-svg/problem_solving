def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    c=0

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            c = c+1
            print("comparisons:",c)
            print("position:",mid)
            break
        elif arr[mid] > target:
            high = mid - 1
        elif arr[mid] < target:
            low = mid + 1

    if low > high:
        print("position:",-1)
        print("comparisons:",c)

arr = [8, 15, 25, 31, 48, 60]
target = 25
binary_search(arr, target)