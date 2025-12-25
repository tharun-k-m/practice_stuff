n=int(input("Enter number of elements in the array: "))
arr=[]
for i in range(0,n-1):
    el=int(input("Enter element:"))
    arr.append(el)
red=int(input("Enter the target value: "))
def twosum(arr,red):
    for i in range(len(arr)):
        for j in range(len(arr)):
            if(i==j):
                pass
            elif(arr[i]+arr[j])==red:
                    return i,j
            else:
                return -1,-1
a,b=twosum(arr,red)
if a==-1:
    print("There is no combintion in these elements to get the sum as",red)
else:
    print("The combinations to get",red,"are ",arr[a],arr[b])
    

