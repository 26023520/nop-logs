num=list(map(int,input().split()))
max=0
for i in num:
  if (i+1) in num:
    length=num.count(i)+num.count(i+1)
    if length>max:
      max=length
print(max)