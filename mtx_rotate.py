r=int(input())
c=int(input())
mtx=[]
for i in range(r):
    l=list(map(int,input().split()))
    mtx.append(l)
res=[]
for i in range(len(mtx[0])):
    rr=[]
    for j in range(len(mtx)):
        r=mtx[c-i+1][j]
        rr.append(r)
    res.append(rr)
print(res)
    
