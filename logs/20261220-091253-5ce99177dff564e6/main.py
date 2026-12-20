n,m=map(int,input().split())
a=list(map(int,input().split()))
ans=[]
for i in range(n-m+1):
  ans.append(str(min(a[i : i+m])))
print(" ".join(ans))
  
