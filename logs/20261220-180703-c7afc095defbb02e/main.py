a=input().split()
k=int(input())
tong=0
for x in a:
  if len(x)==k:
    tong+=int(x)
print(tong)