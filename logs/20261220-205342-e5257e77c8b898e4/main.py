n=int(input())
max_price=-1
for i in range(2,n+1):
  if n%i==0:
    lasonguyento=True
    for j in range(2,int(i**0.5)+1):
      if i%j==0:
        lasonguyento=False
        break
    if lasonguyento:
      max_price=i
print(max_price)