from collections import deque
a,b,t=2,3,4
def wj():
    q=deque()
    path=[]
    m={}
    isol=False
    q.append((0,0))
    while q:
        w=q.popleft()
        print(w)
        if (w[0],w[1]) in m:
            continue
        if w[0]>a or w[0]<0 or w[1]>b or w[1]<0:
            continue
        #path.append([w[0], w[1]])
        m[w[0],w[1]]=1
        if w[0]==t or w[1]==t:
            print(*path)
            break
        q.append([w[0],b])
        q.append([a,w[1]])
        for ap in range(max(a,b)+1):
            c = w[0] + ap
            d = w[1] - ap
            if (c == a or (d == 0 and d >= 0)):
                q.append([c, d])
            c = w[0] - ap
            d = w[1] + ap
            if ((c == 0 and c >= 0) or d == b):
                q.append([c, d])
        q.append([a, 0])
        q.append([0, b])
wj()
