n=int(input())
if n<0:
  print("Nhap lai so")
elif n==0:
  print("0")
elif n==1:
  print("1")
else:
  prev1=1
  prev2=0
  for i in range(2,n+1):
     current=prev1+prev2
     prev2=prev1
     prev1=current
  print(prev1)