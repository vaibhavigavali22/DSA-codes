arr=[12,35,1,10,34,1]
largest=arr[0]
second_largest=None
for i in range(len(arr)):
    if arr[i] > largest:
        second_largest=largest
        largest=arr[i]
    elif arr[i]< largest and (second_largest is None or arr[i]>second_largest):
        second_largest=arr[i]
print("Second largest number is: ",second_largest)