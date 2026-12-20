s=input()
s_clean=""
for c in s:
  if c.isdigit():
      s_clean+=c
  else:
    s_clean+=" "
num=[int(x) for x in s_clean.split()]
tong=sum(num)
tb=tong/len(num) if num else 0
if tb==int(tb):
  tb=int(tb)
print(tong,tb)

