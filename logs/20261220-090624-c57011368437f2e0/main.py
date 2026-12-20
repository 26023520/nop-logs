def fib(n: int) -> int:
   if n==0:
     return0
     prev2,prev1=0,1
     for i in range(1,n+1):
       curr=prev2+prev1
       prev2=prev1
       prev1=curr
      return curr
n= int(input())
print(fib(n))