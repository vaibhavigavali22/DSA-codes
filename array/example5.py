arr=[45,12,67,8,34,21]
smallest=arr[0]
for i in range(len(arr)):
    if arr[i] < smallest:
        smallest = arr[i]
print("Smallest element is: ",smallest)