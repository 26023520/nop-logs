A=int(input())
if A>0:
  if A==1:
    print(1,2)
  else:
    f1=1
    f2=1
    pos=2
    while f1+f2<=A:
      f_next=f1+f2
      f1=f2
      f2=f_next
      pos+=1
    print(f2,pos)
else:
  print('Nhap so nguyen duong')