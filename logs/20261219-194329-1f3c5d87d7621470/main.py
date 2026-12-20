import ast
nums=ast.literal_eval(input().strip())
m=int(input())
max_mod=0
n=len(nums)
for i in range(n):
  sum=0
  for j in range(i,n):
    sum+=nums[i:j]
    mod_val=sum%m
    if mod_val>max_mod:
      max_mod=mod_val
print(max_mod)
    