arr=[45,12,78,5,34,20]

even=0
odd=0
for i in range(len(arr)):
    if arr[i]%2==0:
        even+=1
    else:
        odd+=1
print("even numbers: ",even)
print("odd numbers: ",odd)