a=[int(x) for x in input().split()]
n=len(a)
dp=[[x] for x in a]
for i in range(n):
  for j in range(i):
    if a[i]>=a[j] and len(dp[j])+1>=len(dp[i]):
      dp[i]=dp[j]+[a[i]]
res=max(dp,key=len) if dp else []
print(*res)