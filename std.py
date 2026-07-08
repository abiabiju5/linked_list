class Student:
    def __init__(self, roll_no, name, total):
        self.roll_no = roll_no
        self.name = name
        self.total = total
        self.next = None

    def std_info(self):
        print(f"Roll No: {self.roll_no}, Name: {self.name}, Total: {self.total}")

s1=Student(10,"Joe",543)
s2=Student(20,"John",540)
s3=Student(30,"Jack",600)
s4=Student(40,"Jill",621)
s5=Student(50,"Jane",580)
s1.next=s2
s2.next=s3
s3.next=s4
s4.next=s5
cur=s1
while cur:
    print(cur.roll_no,cur.name,cur.total)
    cur=cur.next