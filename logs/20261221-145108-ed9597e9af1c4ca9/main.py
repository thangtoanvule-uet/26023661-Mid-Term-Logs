def classifyNumber(n):
  tong = 0
  if n == 0:
    return None
  else:
    for i in range(1,n):
      if n % i == 0:
        tong += i
    if tong == n:
      return 0
    if tong < n:
      return -1
    if tong > n:
      return 1


n = int(input())
print(classifyNumber(n))