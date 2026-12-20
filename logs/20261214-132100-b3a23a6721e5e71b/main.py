a=list(map(int,input().split()))
try: 
  b=set(map(int,input().split()))
expect EOFError:
  b=set()
c=[]
for i in a:
    if i in b and i not in c:
      c.append(i)
print(c)