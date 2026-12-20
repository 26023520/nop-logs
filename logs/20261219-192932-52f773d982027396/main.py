list=eval(input())
flat=[]
for sublist in list:
  for item in sublist:
    flat.append(item)
print(flat)