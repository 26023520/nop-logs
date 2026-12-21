def classifyNumber(n): 
  if n<=1:
     return Invalid
   else:
     n=int(input())
     tong=0
     for i in range(1,n):
       if n%i==0:
         tong+=1
         res=[]
         res.append(i)
         if len(res)==tong
           return 0
         elif len(res)<tong:
           return -1
         elif len(res)>tong:
           return 1       
n = int(input())
print(classifyNumber(n))