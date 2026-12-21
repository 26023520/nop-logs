# TODO: Với mỗi x từ 1 đến n, tính số phần tử của dãy Collatz tới 1.
# TODO: Chọn độ dài lớn nhất; nếu hòa, lấy x nhỏ nhất.
# TODO: In x và L, cách nhau một dấu cách.
n=int(input())
best_x=1
max_len=1
for x in range(1,n+1):
  curr=x
  length=1
  while curr!=1:
    if curr%2==0:
      curr=curr//2
    else:
      curr=3*curr+1
    length+=1
  if length>max_len:
    max_len=length
    best_x=x
print(best_x,max_len)
