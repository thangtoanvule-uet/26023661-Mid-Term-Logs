def is_isomorphic(a: str, b: str) -> bool:
    if len(set(str(a))) != len(set(str(b))):
      return False
    else:
      return True

a, b = input().split()
print(is_isomorphic(a, b))