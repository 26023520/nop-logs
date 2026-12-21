n=0
while n<=0:
  n=int(input())
lasonguyento=True
if n<2:
  lasonguyento=False
else:
  for i in range(2,n):
    if n%i==0:
      lasonguyento=False
      break
print(lasonguyento)