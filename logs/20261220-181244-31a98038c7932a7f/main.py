n,t=map(int,input().split())
ngay_thang=[31,29,31,30,31,30,31,31,30,31,30,31]
if t<1 or t>12 or n<1 or n>ngay_thang[t-1]:
  print("invalid")
else:
  ngay_thang=sum(ngay_thang[:t-1])+n
  print(ngay_thang)