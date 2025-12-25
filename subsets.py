res=[]
inp=list(map(int,input().split()))
i=0
s=[]
def ss(i,s):
    if i==len(inp):
        res.append(s[:])
        return
    s.append(inp[i])
    ss(i+1,s)
    s.pop()
    ss(i+1,s)
ss(0,s)
print(res)
    
