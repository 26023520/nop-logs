def tron_mang(a,b):
  tang=True
  if (len(a)>1 and a[0]>a[-1]) or (len(b)>1 and b[0]>b[-1]):
    tang=False
  kq=[]
  while a and b:
    if tang:
      if a[0]<b[0]:
        kq.append(a.pop(0))
      else:
         kq.append(b.pop(0))
    else:
      if a[0]>b[0]:
        kq.append(a.pop(0))
      else:
         kq.append(b.pop(0))
   return kq + a + b
a=list(map(int,input().split()))
b=list(map(int,input().split()))
print(*tron_mang(a,b))