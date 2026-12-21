arr=list(map(int,input().split()))
k=int(input())
res=[]
for i in range(len(arr)):
  for j in range(i+1,len(arr)):
    if arr[i]+arr[j]==k:
      pair=(arr[i],arr[j])
      if pair not in res:
        res.append(pair)
res.sort()
print(res)