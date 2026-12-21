def is_isomorphic(a: str, b: str) -> bool:
    if len(set(str(a))) != len(set(str(b))):
      return False
    else:
      kq = {}
      for i in range(len(a)):
        kq[a[i]] = kq.get(a[i],"") + b[i]
      for value in kq.values():
        if len(value) != 1:
          return False
        else:
          return True
      

a, b = input().split()
print(is_isomorphic(a, b))
