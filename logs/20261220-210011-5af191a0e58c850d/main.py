s=input().strip()
left=0
right=len(s)-1
diff=0
while left <right:
  if s[left]!=s[right]:
    diff+=1
  left+=1
  right-=1
if diff==0:
  print("perfect")
elif diff==1:
  print("good")
else:
  print("bad")