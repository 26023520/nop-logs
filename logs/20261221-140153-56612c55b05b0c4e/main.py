n=int(input())
if n<=0:
  print("No")
else:
  x,y=map(int,input().split())
  x>y and x>0 and y>0
  if x**2-y**2==n:
    print("Yes")