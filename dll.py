class Node:
    def __init__(self,val):
        self.val=val
        self.next=None
        self.prev=None

class DLL:
    def __init__(self):
        self.head=None
        self.n=0
        self.tail=None
        self.h=None

    def traverse_f(self):
        n=self.h
        print(n.val)
        while n:
            print(n.val," --> ",end="")
            n=n.next
        print("None")

    def traverse_r(self):
        n=self.head
        print(n.val)
        while n:
            print(n.val," --> ",end="")
            n=n.prev
        print("None")

    def insert(self,val):
        self.n+=1
        if self.h is None:
            self.h=Node(val)
            self.head=self.h
            self.tail=self.head
            return
        n=Node(val)
        self.head.next=n
        n.prev=self.head
        self.head=self.head.next
        self.tail=self.head
        
    def insert_mid(self,val):
        pass

    def insert_pos(self,pos,val):
        n=Node(val)
        temp=self.head
        if self.n<pos:
            print("not possible")
            return
        if self.n==pos:
            self.tail.next=n
            n.prev=self.tail
        cnt=0
        while self.head.next:
            if cnt==pos:
                temp=self.next
                self.next=n
                n.prev=self
                n.next=temp
                return 
            cnt+=1
            self.head=self.head.next
        return

    def del_last(self):
        pass

    def del_mid(self):
        pass

    def del_pos(self,pos):
        pass

    def del_val(self,val):
        pass

obj=DLL()
obj.insert(1)
obj.insert(2)

obj.traverse_f()
    
