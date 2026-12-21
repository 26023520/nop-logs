n=int(input())
ds=[]
for i in range(n):
  ds.append(input().strip())
idx=ds.index("Nemo")
name1=ds[(idx-1)%n]  
name2=ds[(idx+1)%n]  
print(f"{name1} and {name2}")