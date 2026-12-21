def is_isomorphic(a: str, b: str) -> bool:
      if len(set(a)) != len(set(b)):
        return False
      else:
        kq = {}
        for i in range(len(a)):
          kq[a[i]] = kq.get(a[i],[]) + [b[i]]
        ds = []
        for k,v in kq.items():
          ds.append(len(v))
        if ds[0] != ds[1]:
          return False
        return True
          
            
      

a, b = input().split()
print(is_isomorphic(a, b))
