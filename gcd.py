x=input()
d={'G':16,'F':15}
res=0
idx=0
for i in range(len(x)-1,-1,-1):
    if x[i].isdigit():
        res+=int(x[i])*(17**idx)
    else:
        if x[i] in d:
            res+=d[x[i]]*(17**idx)
    idx+=1
print(res)
        
