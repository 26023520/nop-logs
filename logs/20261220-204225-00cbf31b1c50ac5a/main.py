A=input().strip()
if A=='A' or not (len(A)==1 and 'A'<=A<='Z'):
   print("None")
else:
   c=chr(ord(A)+31)
   print(c)
   