a,b=map(int,input().split())
a,b>0
tong=0
for  i in range(a,b+1):
  if i>=2:
    snt=True
    for k in range(2,int(i**0.5)+1):
      if i%k==0:
        snt=False
        break
      if snt:
        tong+=1
print(tong)