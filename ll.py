class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

    def apend(head,data):
        curr=head
        while(curr.next!=None):
            curr=curr.next
        new_node=Node(data)
        curr.next=new_node
        return

    def length(head):
        if head==None:
            return 0
        if head.next==None:
            return 1
        curr=head
        cnt=0
        while curr.next!=None:
            cnt+=1
            curr=curr.next
        return cnt

    def mnmx(head,n):
        mn,mx=float("inf"),-float("inf")
        if head==None:
            return -1
        if head.next==None:
            return head.data
        curr=head
        while curr.next!=None:
            mx=max(curr.data,mx)
            mn=min(curr.data,mn)
            curr=curr.next
        if n:
            return mx
        else:
            return mn
        return -1
        
        
    def disp(head):
        if head==None:
            return
        if head.next==None:
            print(head.data)
        curr=head
        while curr.next!=None:
            print(curr.data,end="-->")
            curr=curr.next
        print("None")
        return

    def insert(head,data,pos):
        if pos<0 or pos>head.length():
            return
        new_node=Node(data)
        if pos==0:
            new_node.next=head
            return new_node
        else:
            curr=head
            while pos>2:
                curr=curr.next
                pos-=1
            temp=curr.next
            curr.next=new_node
            new_node.next=temp
            return head
        return

    def delval(head,val):
        if head==None:
            print("Empty linked list")
        if head.data==val:
            return
        prev=head
        while prev.next!=None:
            if prev.next.data==val:
                curr=prev.next
                prev.next=prev.next.next
                curr.next=None
                return head
            prev=prev.next
        print("No node present with value ",val,"in the linked list")
        return head

    def delidx(head,idx):
        if head==None:
            print("Empty")
            return
        if idx==0:
            return head.next
        idx_cnt=0
        curr=head
        while curr.next!=None:
            if idx_cnt==idx:
                curr.data=curr.next.data
                curr.next=curr.next.next
                return head

            idx_cnt+=1
            curr=curr.next
        print("Index out of range")
        return head

    def search(head,ele):
        if head==None:
            return
        curr=head
        idx=0
        while curr.next!=None:
            if curr.data==ele:
                print(ele," is present at ",idx,"position")
                return
                print(ele," is not present in ll")
                return
        return

    def merge(h1, h2):
        if h1 is None:
            return h2
        if h2 is None:
            return h1
        curr = h1
        while curr.next!=None:
            curr = curr.next
        curr.next = h2
        return h1
                
        
            

            
            
        

n=Node(0)


for i in range(10):
    n.apend(i+1)
    n.disp()

print()
n.insert(99,4)
n.disp()
n.delval(9)
n.disp()
n.delidx(3)
n.disp()

m=Node(11)
m.apend(12)
m.apend(13)
n.merge(m)
n.disp()
n.search(11)
n.disp()


