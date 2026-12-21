# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
# TODO: Kiểm tra số dương đầu tiên có nguyên tố không; in True hoặc False.
n = int(input())
if n <= 0:
  n = int(input())

so_nt = True
if n < 2:
  so_nt = False
else:
  for i in range(2,int(n**(1/2)+1)):
    if n % i == 0:
      so_nt = False
if so_nt:
  print("True")
else:
  print("False")
    
  