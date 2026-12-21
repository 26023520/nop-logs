days={
  2:'Monday',
  3:"Tuesday",
  4:'Wednesday',
  5:"Thursday",
  6:'Friday',
  7:"Saturday",
  8:'Sunday',
}
n=int(input())
if n in days:
  print(days[n])
else: 
  print("gia tri khong hop le")