a=input().strip()
b=input().strip()
c=input().strip()
d=input().strip()
list=[
  (a,'A'),
  (b,'B'),
  (c,'C'),
  (d,'D')
]
list.sort()
kq=[item[1] for item in list]
print(" ".join(list))