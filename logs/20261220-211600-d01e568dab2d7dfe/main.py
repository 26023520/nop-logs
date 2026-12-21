ds=eval(input())
chan=[x for x in ds if x%2==0]
le=[x for x in ds if x%2!=0]
chan.sort()
le.sort(reverse=True)
kq=chan+le
print(kq)