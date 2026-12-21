def classifyNumber(n): 
  if n<=1:
     return -1
  else:
     tong=0
     for i in range(2,n):
       if n%i==0:
         tong+=1
         res=[]
         res.append(i+1)
         if len(res)==tong:
           return 0
         elif len(res)<tong:
           return -1
         elif len(res)>tong:
           return 1       
n = int(input())
print(classifyNumber(n))