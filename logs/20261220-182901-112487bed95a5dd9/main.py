s=list(input().strip())
n=len(s)
ans ="".join(s)
for i in range(n):
  for j in range(i+1,n):
    if s[i]!="0" and s[j]!="0":
    s[i],s[j]=s[j],s[i]
    if s[0]!="0":
        ans=so_moi
    s[i],s[j]=s[j],s[i]
print(ans)