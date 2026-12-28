
target = int(input())
def Binarysearch(arr,target):
    low = 0
    high = len(arr) - 1
    res = -1
    c = 0
    

    while low <= high:
        mid = (low + high) // 2
        c=c+1  
        
        if arr[mid] == target:
            res  = mid
            break
        elif arr[mid] < target:
            low = mid + 1
        elif arr[mid] > target:
            high = mid - 1
    print("comparisons:",c)
    print("position:",res)

Binarysearch([10,15,28,29,30,31,34,39,41,50,90],target)