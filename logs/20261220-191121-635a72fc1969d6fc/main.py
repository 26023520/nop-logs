ds=list(map(int,input().split()))
k=int(input())
nums=sorted(x for x in ds if len(str(abs(x)))==k)
chan=0
res=[]
for x in ds:
  if len(str(abs(x)))==k:
    res.append(nums(chan))
    chan+=1
  else:
    res.append(x)
print(*res)