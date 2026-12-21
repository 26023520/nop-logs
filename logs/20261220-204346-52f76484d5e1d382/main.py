import sys
import math
data=sys.stdin.read().split()
x0=float(data[0])
y0=float(data[1])
R= float(data[2])
x1=float(data[3])
y1=float(data[4])
d= math.hypot(x1-x0,y1-y0)
if math.isclose(d,R,rel_tol=1e-9,abs_tol=1e-9):
  print(f"A({x1}, {y1}) nam tren duong tron")
elif d<R:
  print(f"A({x1}, {y1}) nam trong duong tron")
else:
  print(f"A({x1}, {y1}) nam ngoai duong tron")