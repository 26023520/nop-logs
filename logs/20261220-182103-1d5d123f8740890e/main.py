s=list(input().split())
n=len(s)
ans = None
for i in range(n):
  for j in range(i+1,n):
    s[i],s[j]=s[j],s[i]
    if s[0]!="0":
      so_moi="".join(ans)
    else:
      ans=so_moi
    s[i],s[j]=s[j],s[i]
print(ans)