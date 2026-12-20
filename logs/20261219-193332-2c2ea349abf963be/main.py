nums=list(map(int,input().split()))
n=len(nums)
res=[]
for i in range(n):
  count=0
  for j in range(i+1,n):
    if nums[j]<nums[i]:
      count+=1
  res.append(count)
print(count)
    