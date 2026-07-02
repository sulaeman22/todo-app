arr = [1,4,7,2,0,9,0,4,7,0,0,4,1]
num = 0
new_arrr = []
n = len(arr)

for i in range(n):
    if arr[i] != 0:
        new_arrr.append(arr[i])
    else:
        num += 1

print(new_arrr)
new_arrr.extend([0]*num)
print(new_arrr)

