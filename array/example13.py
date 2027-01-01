arr=[5,8,5,9,10,5]
val=5
k=0
for i in range(len(arr)):
    if arr[i]==val:
        pass
    else:
        arr[k]=arr[i]
        k+=1
print("k=",k)