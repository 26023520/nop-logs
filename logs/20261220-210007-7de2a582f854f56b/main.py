n=int(input())
n<10*6
dem=0
for i in range(2,n+1,2):
  if n%i== 0 :
    dem+=1
print(dem)