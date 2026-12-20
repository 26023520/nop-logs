a,b,c=map(float,input().split())
if a>0 and b>0 and c>0 and a+b>c and a+c>b and b+c>a:
  if a==b==c:
    print("Tam giac deu")
  elif a==b or a==c or b==c:
    print("Tam giac can")
  else:
    print("Tam giac thuong")
else:
  print("Khong phai tam giac")