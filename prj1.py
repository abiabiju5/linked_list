class order:
    def __init__(self, id, date, price):
        self.id=id
        self.date=date
        self.price=price
        self.next=None
        self.prev=None
    
    def discount(self):
        self.price=self.price-(self.price*0.02)

o1=order(101,"07-07-2026",1500)
o2=order(102,"12-07-2026",950)
o3=order(103,"10-07-2026",1700)
o4=order(104,"01-07-2026",1200)
o5=order(105,"05-07-2026",1300)
o1.next=o2
o2.prev=o1
o2.next=o3
o3.prev=o2
o3.next=o4
o4.prev=o3
o4.next=o5
o5.prev=o4
cur=o1
while cur:
    print(cur.id,cur.date,cur.price)
    cur=cur.next 

o6=order(106,"15-07-2026",1400)
o5.next=o6
o6.prev=o5
print("After adding a new order:")
cur=o1
while cur:
    print(cur.id,cur.date,cur.price)
    cur=cur.next 

cur=o1
while cur:
    if cur.price<=1000:
        print("Order with price less than or equal to 1000:")
        print(cur.id,cur.date,cur.price)
    cur=cur.next 

cur=o1
print("After applying discount:")
while cur:
    cur.price=cur.discount()
    print(cur.id,cur.date,cur.price)
    cur=cur.next

