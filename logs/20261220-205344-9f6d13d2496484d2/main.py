a,b=map(int,input().split())
tong_a=1 if a>1 else 0
for i in range(2,int(a**0.5)+1):
  if a%i==0:
    tong_a+=i
    if i!=a//i:
      tong_a+=a//i
tong_b=1 if b>1 else 0
for i in range(2,int(b**0.5)+1):
  if b%i==0:
    tong_b+=i
    if i!=b//i:
      tong_b+=b//i
if tong_a==b and tong_b==a:
  print("true")
else:
  print("false")