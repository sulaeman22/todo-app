arr = [64, 34, 25, 5, 22, 11, 90, 12]
n = len(arr)

for i in range(n-1):
    min_index = i
    for j in range(i+1, n):
        if arr[j] < arr[min_index]:
            min_index = j
    arr[i], arr[min_index] = arr[min_index], arr[i]
            
    print(arr)
        

    

#go through the array
#look for the smallest number
#remember that number
#compare all the other numbers and see if itsthe smallest or not
#start from the starting position, placing the smallest value in the begining
#keep increasing the value of the position to plce the remaining values consequtively
