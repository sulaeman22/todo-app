arr = [3,4,7,2,9,4,7,1,23,3,5]
n = len(arr)
print(n)
for i in range(n-1):
    for j in range(n-i-1):
        
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]
    print(arr)
    print(j)
    print(i)

#10-