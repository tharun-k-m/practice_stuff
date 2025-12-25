class Stack:
    top=-1
    def __init__(self,n):
        self.stack=[0]*n
        self.n=n
    def isFull(self):
        return self.top==self.n-1

    def isEmpty(self):
        return self.top==-1
    
    def push(self,n):
        if self.isFull():
            print("you cant push anymore, its already full. Try after poping some elements")
            return
        self.stack[self.top+1]=n
        self.top+=1
        
        
    def pop(self):
        if self.isEmpty():
            print("Stack is empty")
            return
        topVal=self.stack[self.top]
        self.stack[self.top]=0
        self.top-=1
        return topVal

    def peek(self):
        if self.isEmpty():
            print("Stack is empty")
            return
        return self.stack[self.top]
        
        
class DynamicStack:
    top=-1
    def __init__(s):
        s.stack=[0]
        s.n=1
        
    def double(s,n):
        temp=[0]*s.n
        s.n=s.n*2
        s.stack+=temp
    def half(s):
        if s.top==s.n//2:
            m=s.n//2
            s.stack=s.stack[:m+1]
            s.n=m
        
    def isFull(s):
        return s.top==s.n-1
    def isEmpty(s):
        return s.top==-1
    def push(s,n):
        if s.isFull():
            s.double(n)
        s.stack[s.top+1]=n
        s.top+=1
    def pop(s):
        if s.isEmpty():
            print("Stack is empty")
            return
        topVal=s.stack[s.top]
        s.stack[s.top]=0
        s.top-=1
        #s.half()
        return topVal
    def peek(s):
        if s.isEmpty():
            print("Stack is empty")
            return
        return s.stack[s.top]
        
