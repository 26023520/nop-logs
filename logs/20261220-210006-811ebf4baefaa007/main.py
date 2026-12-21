s=input().split()
n=int(s[0]) if len(s)==1 else 1
for k in range(n):
  a,b=map(int,input().split()) if len(s)==1 else map(int,s)
  tong=0
  for x in range(a,b+1):
     if x>1:
       ok=1
       for i in range(2,int(x**0.5)+1):
          if x%i==0:
            ok = 0
            break 
       if ok == 1:
              tong+=x
  print(tong)