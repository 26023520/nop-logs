ds=list(map(int,input().split()))
le=sorted(x for x in ds if x%2!=0)
chan=0
kq=[]
for x in ds:
  if x%2!=0:
    kq.append(le[chan])
    chan+=1
  else:
    kq.append(x)
print(*kq)
    