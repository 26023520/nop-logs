a=list(map(int,input().split()))
res=[a[0]]
cur=[a[0]]
for i in range(1,len(a)):
  if a[i]>a[i-1]:
    cur.append(a[i])
    if len(cur)>len(res):
      res=cur
    else:
      cur=[a[i]]
print(*res)