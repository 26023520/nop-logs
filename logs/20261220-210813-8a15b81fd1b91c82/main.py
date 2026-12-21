n=int(input())
n>0
side=input().strip()
if side=="L":
  k=(n+1)//2
  m=k+(k+5)//12
  print(2*m-1)
else:
  k=n//2
  m=k+(k-1)//12
  print(2*m)
