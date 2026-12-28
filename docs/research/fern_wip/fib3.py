from fib import *; import itertools
T=[14,30,33,8,7,18,21,28,27,15]
push={11:[14],4:[7],24:[27]}
base=[8,4,15,11,18,21,28,24,30,33]
R={}
for inl in itertools.product((0,1),repeat=3):
  s=[]
  for b in base:
    s+= push[b] if b in push and inl[(4,11,24).index(b)] else [b]
  for ks in itertools.product((-1,-2,-3),repeat=3):
    R.setdefault(tuple(order(s,push,dict(zip((4,11,24),ks)))),(inl,ks))
print(len(R)); print([v for k,v in R.items() if list(k)==T])
for sw in itertools.permutations((8,4,15,11)):
  for ks in itertools.product((-1,-2,-3),repeat=3):
    s=list(sw)+base[4:]
    if order(s,push,dict(zip((4,11,24),ks)))==T: print('perm',sw,ks)
for i in range(10):
  for j in range(10):
    s=base[:]; x=s.pop(i); s.insert(j,x)
    for ks in itertools.product((-1,-2,-3),repeat=3):
      if order(s,push,dict(zip((4,11,24),ks)))==T: print('move',base[i],j,ks)
s0=base
for ks in itertools.product((-1,-2,-3),repeat=3):
  for a,b in itertools.combinations(range(10),2):
    s=base[:]; s[a],s[b]=s[b],s[a]
    if order(s,push,dict(zip((4,11,24),ks)))==T: print('swap',base[a],base[b],ks)
