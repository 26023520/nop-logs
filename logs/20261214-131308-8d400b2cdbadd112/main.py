a=list(map(int,input().split()))
b=set(map(int,input().split()))
c=[]
if b==[]:
  print("khong ton tai")
else:
  for i in a:
    if i in b and i not in c:
      c.append(i)
print(c)