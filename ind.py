n=int(input())
def vs(i,li):
    c=0
    while(set(li)>1):
        for x in range(len(li)):
            if li[x]==i:
                li[x-1],li[x+1]=i,i
        c+=1
    print(i,c)


for i in range(n):
    nn=int(input())
    li=list(map(int,input().split()))
    l=[]
    l=list(set(l))
    for j in l:
        x,z=vs(j,li)
        print(x,z)
