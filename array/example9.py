arr=[11,22,33,44,55,66,77]
smallest=arr[0]
largest=arr[0]
for i in range(len(arr)):
    if arr[i]> largest:
        largest=arr[i]
    elif arr[i]<smallest:
        smallest=arr[i]
print("smalllest:",smallest,"largest:",largest)