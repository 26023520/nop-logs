def test(s):
  stack=[]
  map={')':'(',']':'[','}':'{'}
  for char in s:
    if char in map:
      yeuto=stack.pop() if stack else []
      if map[char]!=yeuto:
        return "NO"
    elif char in map.values():
      stack.append(char)
  return "YES" if not stack else "NO"
s=input().strip()
print(test(s))