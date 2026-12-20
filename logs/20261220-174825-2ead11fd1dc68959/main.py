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
print(majority([1,2,1,1,3,1,1]))
print(majority([1,2,3,1,4]))