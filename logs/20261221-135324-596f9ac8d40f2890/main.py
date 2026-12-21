n=int(input())
x,y=map(int,input().split())
x>y
if n<=0:
  print("No")
  if x**2-y**2==n:
     print("Yes")
   