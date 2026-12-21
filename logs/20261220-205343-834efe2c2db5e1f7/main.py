C=int(input())
F=int(input())
if F%2==0:
  cho=(F-2*C)//2
  ga=C-cho
  if ga>=0 and cho >=0:
    print(f"{ga} {cho}")
  else:
    print("invalid")
else:
  print("invalid")