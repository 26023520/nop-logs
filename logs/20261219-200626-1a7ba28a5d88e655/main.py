num=list(map(int,input().split()))
res={}
for i in num:
  res[i]=res.get(i,0)+1
xoa=0
for i,j in res.items():
  if i==0 or j<i:
    xoa+=j
  else:
    xoa+=j-i
if xoa==0:
  print("Yes")
else:
  print("No")
  print(xoa)