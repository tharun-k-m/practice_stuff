li=list(map(int,input().split()))
target=int(input())
s=0
res=[]
print(len(li))
for i in range(len(li)):
    for j in range(i+1,len(li)+1):
        if sum(li[i:j])==target:
            res.append(li[i:j])
        
print(*res)        
        
    
    
    
