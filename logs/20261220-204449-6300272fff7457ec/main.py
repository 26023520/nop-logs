dong_nhap=input().split()
a=int(dong_nhap[0])
op=dong_nhap[1]
b=int(dong_nhap[2])
if op=='+':
  print(a+b)
elif op=="-":
  print(a-b)
elif op=="*":
  print(a*b)
elif op=="/":
   if b==0:
     print("ERROR")
   else:
     c=a/b
     print(f"{c:.2f}")
else:
   print("ERROR")