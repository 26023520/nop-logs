s=list(input()).split())
n=len(s)
ans s None
for i in range(n):
  s[i],s[j]=s[j],s[i]
  if s[0]!="0":
    so_moi="".join(ans)
  esle:
    ans=so_moi
  s[i],s[j]=s[j],s[i]
print(ans)