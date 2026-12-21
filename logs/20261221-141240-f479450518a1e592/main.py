a = float(input())
b = float(input())
c = float(input())
if a == 0 and b == 0 and c == 0:
  print("Vo so nghiem")
elif a == 0 and b == 0 and c != 0:
  print("Vo nghiem")
elif a == 0:  
  n = -c/b
  if n == 0:
    print("Nghiem x = 0.0")
  else:
    print(f"Nghiem x = {n:.2f}")
elif (b**2-4*(a*c)) == 0:
  h = -b/(2*a)
  if h == 0:
    print("Nghiem kep x = 0.0")
  else:  
    print(f"Nghiem kep x = {h:.2f}")
else:
  delta = b**2 - 4*(a*c)
  x1 = (-b + delta**(1/2))/(2*a)
  x2 = (-b - delta**(1/2))/(2*a)
  t = min(x1,x2)
  h = max(x1,x2)
  print(f"Nghiem x1 = {t:.2f}, x2 = {h:.2f}")
