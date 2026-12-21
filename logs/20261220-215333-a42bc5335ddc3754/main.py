def dem(arr,x):
  tong=0
  n=len(arr)
  for i in range(n):
    for j in range(i+1,n):
       if arr[i]+arr[j]==x:
         tong+=1
  return tong
arr=list(map(int,input().split()))
x=int(input())
print(dem(arr,x))