arr = list(map(int,input("Enter the elements of the array : ").split()))
n = len(arr)
j = 0
for i in range(n):
    j = i
    while(j > 0 and arr[j-1] > arr[j]):
        arr[j-1], arr[j] = arr[j], arr[j-1]
        j -= 1
    print(arr)
print("Sorted array : ", arr)
