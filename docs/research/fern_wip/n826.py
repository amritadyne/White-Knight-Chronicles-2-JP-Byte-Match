import os,sys,re,collections; S=os.environ['S']; sys.path.insert(0,S); from n823 import V,W,wb,OT,G,AB,YB; from n824 import dc; import bat; from dual_c import comp
from multiprocessing import Pool
def sig(L):
  o=[]
  for x in L:
    m=re.match(r'addi r\d+,r1,(\d+)$',x)
    if m and (not o or o[-1]!=m.group(1)) : o.append(m.group(1))
  f=[]
  [f.append(x) for x in o if x not in f]
  return ' '.join(f)
def one(a):
  try: return a[1],sig(comp(YB,a[0],['-O2']))
  except Exception as e: return a[1],'ERR'
if __name__=='__main__':
  print('target',sig(bat.target(AB)))
  J=[]
  for v in ('0','ac','l2','l3'):
    for w in ('0','sw'):
      b=W[w](wb(OT,gl=G['g1'],f=V[v]))
      for n in (0,100,416,468,546,702,900): J.append((dc(b,n),v+w+':%d'%n))
  d=collections.defaultdict(list)
  with Pool(3) as p:
    for a,b in p.map(one,J): d[b].append(a)
  for k in d: print(k,d[k])
