class customer:
    def __init__(self, id, name, place, phonenum, email, location):
        self.id=id
        self.name=name
        self.place=place
        self.phonenum=phonenum
        self.email=email
        self.location=location
        self.next=None

c1=customer(101,"Joe","Newyork",1234567890,"joe@email.com","USA")
c2=customer(102,"John","London",9876543210,"john@email.com","UK")
c1.next=c2
cur=c1
while cur:
    print(cur.id,cur.name,cur.place,cur.phonenum,cur.email,cur.location)
    cur=cur.next 
