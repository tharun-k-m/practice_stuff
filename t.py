class Node:
    def __init__(s,val):
        s.val=val
        s.l=None
        s.r=None

class Tree:
    def __init__(s):
        s.root=None

    def insert(s,val):
        if not s.root:
            s.root=Node(val)
            return
        def fn(node,val):
            if val<=node.val:
                if node.l:
                    fn(node.l,val)
                else:
                    node.l=Node(val)
                return
            else:
                if node.r:
                    fn(node.r,val)
                else:
                    node.r=Node(val)
        fn(s.root,val)


    def preorder(s):
        if not s.root:
            return []
        def fn(node):
            if not node:
                return []
            a=[]
            a.append(node.val)
            a.extend(fn(node.l))
            a.extend(fn(node.r))
            return a

        return fn(s.root)

    def inorder(s):
        if not s.root:
            return []
        def fn(node):
            if not node:
                return []
            a=[]
            a.extend(fn(node.l))
            a.append(node.val)
            a.extend(fn(node.r))
            return a

        return fn(s.root)
            
            
    def postorder(s):
        if not s.root:
            return []
        def fn(node):
            if not node:
                return []
            a=[]
            a.extend(fn(node.l))
            a.extend(fn(node.r))
            a.append(node.val)
            return a

        return fn(s.root)
            

    def bfs(s,node):
        q=[node]
        while q:
            print(q[0].val)
            if q[0].l:
                q.append(q[0].l)
            if q[0].r:
                q.append(q[0].r)
            q.pop(0)

    def levelorder(s):
        res=[]
        q=[]
        while q:
            n=q.pop(0)
            

import random          
t=Tree()
x=[5,4,6,3,2,1,8,7,9]
for i in x:
    t.insert(i)
