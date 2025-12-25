s=input("Enter a string: ")
print(s)
count=0
for i in range(2):
    for j in range(len(s)):
        if i==j:
               pass
        else:
            while(s[i]!=s[j]):
                    count+=1
print(count)
