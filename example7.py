arr=[12,5,8,2,15,7]
largest=arr[0]
second_largest=None
third_largest=None

for i in range(1,len(arr)):
    if arr[i] > largest:
        third_largest=second_largest
        second_largest=largest
        largest=arr[i]
    elif arr[i] <largest and (second_largest is None or second_largest < arr[i]):
        third_largest=second_largest
        second_largest=arr[i]
    elif arr[i] < second_largest and (third_largest is None or arr[i]>third_largest):
        third_largest=arr[i]


print("Third largest number is :",third_largest)