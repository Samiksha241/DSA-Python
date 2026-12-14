arr = list(map(int , input("Enter elements of the array : ").split()))
print("Unsorted array : ", arr)
n = len(arr) 
for i in range(n-1):
    minIndex = i
    for j in range(i+1,n):
        if arr[j] < arr[minIndex]:
            minIndex = j
    arr[i], arr[minIndex] = arr[minIndex], arr[i]
    print(arr)
print("Sorted array : " , arr)