def test(s):
  stack=[]
  map={')':'(',']':'[','}':'{'}
  for char in s:
    if char in map:
      yeuto=stack.pop() if stack else []
      if map[char]!=yeuto:
        return "No"
    elif char in map.values():
      stack.append(char)
  return "Yes" if not stack else "No"
s=input().strip()
print(test(s))