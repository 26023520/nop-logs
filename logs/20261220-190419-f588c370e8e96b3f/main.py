ds=list(map(int,input().split()))
so=sorted(ds[0::2])
ds[0::2]=so
print(*ds)