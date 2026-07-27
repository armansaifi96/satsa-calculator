a = float(input("enter first:"))
b = float(input("enter second:"))
c = input("Mathematical Operators:")

if c == "+":
 ans = a + b   
 print("ans =", ans)

elif c == "-":
 ans = a - b
 print("ans =", ans)

elif c == "*":
  ans = a * b
  print("ans =", ans)

elif c == "/":
  if b!=0:
    ans = a / b 
    print("ans =", ans)
  else:
    print("Error: Zero se divide nahi kar sakte!")
else:
    print("Galat Operator chuna hai!")
  