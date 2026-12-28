import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n583 import *
from concurrent.futures import ThreadPoolExecutor
def hogs(N,m,c):
  o=['static inline u32 hg%d(u32 x) { %s return x; }'%(i,' '.join('x = x * %d + (x >> %d);'%(2*j+3+i,j%7+1) for j in range(m))) for i in range(N)]
  return '\n'.join(o)+'\nu32 stub_hog(u32 x) { %s return x; }\n'%' '.join(' '.join('x += hg%d(x + %d);'%(i,q) for q in range(c)) for i in range(N))
def w2(N,m,c): i=b.index('typedef char E;'); return b[:i]+hogs(N,m,c)+b[i:]
def f(q):
  try: o=comp(sy,w2(*q),['-O2']); return (q,len(o),sum(x.startswith('bl') for x in o))
  except Exception as e: return (q,str(e)[:80])
if __name__=='__main__':
  Q=[(N,m,c) for m,c in ((3,2),(6,2)) for N in (50,150,400,900)]
  with ThreadPoolExecutor(4) as ex: print(list(ex.map(f,Q)))
