a=int(input())
b=a*1500
c=50*1500+(a-50)*2000
d=50*1500+50*2000+(a-100)*3000
if 0<=a<=50:
  print(b)
elif 51<=a<=100:
  print(c)
elif 101<=a:
  print(d)
  