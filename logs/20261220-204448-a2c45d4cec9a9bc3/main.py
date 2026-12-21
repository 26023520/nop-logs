a=float(input())
b=a%1
c=a-b
if b==0:
  d=c
else:
  d=c+1
if (a>=0 and b>=0.5) or (a<0 and b>0.5):
  e=c+1
else: 
  e=c
print(f"{d:.0f} {c:.0f} {e:.0f}")

