# Write your code here
n=int(input().strip())
x=abs(n)
if x==0:
  ans=1
else:
  for i in range(1,x+1):
    x//=10
    if x==0:
      ans=i
      break
print(ans)