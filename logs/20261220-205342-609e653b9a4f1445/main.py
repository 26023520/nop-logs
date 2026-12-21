# Write your code here
import math
n=int(input().strip())
limit=math.isqrt(n)
res=[]
for k in range(1,limit+1):
  sq=k*k
  s=str(sq)
  if len(set(s))==len(s):
    res.append(s)
if res:
  print(" ".join(res))
else:
  print("no number")