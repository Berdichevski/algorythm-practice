def maxFitLenFinder(n,arr):
    maxFitLen = -1
    maximum = max(arr)
    for i in range (1,n-1):
        if (str(arr[i])[-1] == '5') and (arr[i-1] == maximum) and (arr[i+1] < arr[i]) and (arr[i] > maxFitLen):
            maxFitLen = arr[i]

    return maxFitLen

def placeCalc(fitLen, arr):
    if fitLen == -1:
        return 0
    arr = sorted(arr, reverse=True)
    for i in range (len(arr)):
        if arr[i] == fitLen:
            return i+1
    return 0

n = int(input())
arr = list(map(int, input().split()))
print(placeCalc(maxFitLenFinder(n,arr),arr))