N=int(input().strip())
if N==0:
  print(1)
else:
  a,b=0,1
  pos=2
  found=False
  while b<=N:
    if b==N:
      print(pos)
      found=True
      break
    a,b=b,a+b
    pos+=1
  if not found:
    print("invalid")
