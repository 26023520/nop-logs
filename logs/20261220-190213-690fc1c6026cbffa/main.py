n=int(input())
best=[]
cur=[]
for x in range(4,n):
  la_hop_so=False
  for i in range(2,int(x**0.5)+1):
    if x%i==0:
      la_hop_so=True
      break
  if la_hop_so:
     cur.append(x)
     if len(cur)>len(best):
       best=cur[:]
  else:
       cur=[]
print(*best,sep=" ,")