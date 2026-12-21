n= int(input())
if n<=1:
  print("Khong ton tai k")
else:
  k=0
  s=0
  while s+(k+1)<n:
    k+=1
    s+=k
  print(f"{k} {s}")
  