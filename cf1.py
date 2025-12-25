n=int(input())
def solve_lock(n):
    s=list(str(n))
    for i in range(len(s)-1):
        if s[i]==s[i+1]=='3':
            s.remove(s[i])
            s.remove(s[i])
    c=1
    x=0
    for i in range(len(s)):
        x+=int(s[i])*(10**(len(s)-c))
        c+=1
                     
    while x!=0:
        if x>=33:
            x-=33
        if (x<33 and x>0) or x<0:
            return False
        if x==0:
            return True
        
for i in range(n):
    nn=int(input())
    r=solve_lock(nn)
    print(r)
    
