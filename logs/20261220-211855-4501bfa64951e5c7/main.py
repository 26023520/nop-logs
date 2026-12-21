s=input().strip()
k=int(input())
xoa=len(s)-k
kq=[]
for c in s:
  while xoa>0 and kq and kq[-1]<c:
    kq.pop()
    xoa-=1
  kq.append(c)
print("".join(kq[:k]))
