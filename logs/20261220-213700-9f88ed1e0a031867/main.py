def count_occurrences(arr: list, x: int) -> int:
  count=0
  for item in arr:
    if item==x:
      count+=1
  return count
arr=list(map(int,input().split()))
x=int(input())
print(count_occurrences(arr,x))