def reverse_num(x):
  return int(str(x)[::-1])
def is_palindrome(x):
  s=str(x)
  return s==s[::-1]
n=int(input())
steps=0
while not is_palindrome(n):
  n=n+reverse_num(n)
  steps+=1
print(steps,n)