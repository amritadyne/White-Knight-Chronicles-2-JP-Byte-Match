import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from n581 import *
from dual_c import comp; from concurrent.futures import ThreadPoolExecutor
b={x[1]:x[0] for x in J}['01000u']
PAD='static inline __attribute__((always_inline)) void pad_(u32 x) { %s }\n'
def w(K):
  t=b.replace('typedef char E;','typedef char E;\n'+PAD%' '.join('x = x * %d + (x >> %d);'%(2*j+3,j%7+1) for j in range(K)),1)
  return t.replace('  @','').replace('if (mod == 0) f[2]','pad_(mod);\n  if (mod == 0) f[2]',1)
def f(K):
  o=comp(sy,w(K),['-O2']); return K,len(o),sum(x.startswith('bl') for x in o)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex: print(list(ex.map(f,(0,50,100,200,300,400,500,600,700,900,1200))))
