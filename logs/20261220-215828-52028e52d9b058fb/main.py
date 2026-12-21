def found(ds):
  if not ds:
    return 0
  dem={}
  for x in ds:
    dem[x]=dem.get(x,0)+1
  max_lan=0
  kq=None
  for x in ds:
    if dem[x]>max_lan:
      max_lan=dem[x]
      kq=x
  print(f"{kq} xuat hien nhieu nhat, som nhat, {max_lan} lan")
  return kq
ds=input().split()
found(ds)