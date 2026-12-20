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
kq=[items[i] for item in list]
print(" ".join(list))