n=int(input())
num=list(map(int.input().split()))
res=[]
for i in range(n-1,-1,-1):
  if num[i]==7:
    res.append(i)
if len(res)>0:
  print(*res)
else:
  print("Not found")