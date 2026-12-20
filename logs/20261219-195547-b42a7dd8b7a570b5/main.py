a=input().strip()
b=input().strip()
c=input().strip()
d=input().strip()
list=[
  (a.lower(),'A'),
  (b.lower(),'B'),
  (c.lower(),'C'),
  (d.lower(),'D')
]
list.sort()
kq=[item[1] for item in list]
print(list[0][1],list[1][1],list[2][1],list[3][1])