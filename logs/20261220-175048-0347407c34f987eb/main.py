def majority(nums):
  if not nums:
    return "not found"
  cap=None
  tong=0
  for x in nums:
    if tong==0:
      cap=x
      tong=1
    elif x==cap:
      tong+=1
    else:
      tong-=1
  if nums.count(cap)>len(nums)//2:
    return cap
  return "not found"
s=input().strip()[1:-1]
nums=[int(x) for i=x in s.split(",")] if s else []
print(majority(nums))