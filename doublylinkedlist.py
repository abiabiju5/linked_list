class node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

n1 = node(10)
n2 = node(20)
n3 = node(30)
n4 = node(40)
n1.next = n2
n2.prev = n1
n2.next = n3
n3.prev = n2
n3.next = n4
n4.prev = n3
cur = n1
while cur:  
    print(cur.data)
    cur = cur.next  

cur=n4
while cur:
    print(cur.data)
    cur=cur.prev