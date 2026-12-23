arr=[22,11,2006,45,60]
smallest=arr[0]
second_smallest=None

for i in range(len(arr)):
    if arr[i] < smallest:
        second_smallest=smallest
        smallest=arr[i]
    elif arr[i]> smallest and (second_smallest is None or arr[i]<second_smallest):
        second_smallest=arr[i]

print("Smallest number is :",smallest,"Second_smallest is: ",second_smallest)