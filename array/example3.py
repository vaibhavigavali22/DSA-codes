text= input("Enter your text: ")
dictionary={}

for i in text:
    if i in dictionary:
        dictionary[i]= dictionary[i]+1
    else:
        dictionary[i]=1
print(dictionary)