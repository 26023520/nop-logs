password= input().strip()
co_hoa=False
co_thuong=False
co_so=False
for c in password:
  if 'A'<=c<='Z':
    co_hoa=True
  elif 'a'<=c<='z':
    co_thuong=True
  elif '0'<=c<='9':
    co_so=True
if len(password)>=8 and co_hoa and co_thuong and co_so:
  print("Valid")
else:
  print("Invalid")