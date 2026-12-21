def is_isomorphic(a: str, b: str) -> bool:
    if len(str(a)) != len(set(str(b))):
      return False
    else:
      return True

a, b = input().split()
print(is_isomorphic(a, b))