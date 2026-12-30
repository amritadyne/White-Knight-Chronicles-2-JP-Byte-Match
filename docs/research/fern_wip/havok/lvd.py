# lvd.py ADDR BASE N: explicit recursion levels, coordinate descent over per-level body rewrites
import re,os,sys,random; S=os.environ['S']; sys.path[:0]=[S]
from multiprocessing import Pool
import gmk,swp,orq
a,base,N=sys.argv[1:4]; N=int(N); t=open(base).read(); PR='void %s(T* a, int d, int h, Ls l)'
e=t.index('// as'); q=t.rfind(PR%'xg'+' {',0,e); f=t[q:e]; opp={'<':'>','>':'<','<=':'>=','>=':'<='}
def alts(f):
  A=[f]; 
  def add(x):
    if x not in A: A.append(x)
  for m in re.finditer(r'\b([ijdh]) (<=|>=|<|>) ([ijdh])\b',f): add(f[:m.start()]+'%s %s %s'%(m[3],opp[m[2]],m[1])+f[m.end():])
  for m in re.finditer(r'(?<![\w(])a\[([ij])\]',f): add(f[:m.start()]+'*(a + %s)'%m[1]+f[m.end():])
  for m in re.finditer(r'(?<!&)a\[([ij])\]',f):
    add(f[:m.start()]+'*(T*)((u32)a + %s * sizeof(T))'%m[1]+f[m.end():]); add(f[:m.start()]+'*(T*)(%s * sizeof(T) + (u32)a)'%m[1]+f[m.end():]); add(f[:m.start()]+'*(a + %s)'%m[1]+f[m.end():])
  for x,y in (('i = h; j = d;','j = d; i = h;'),('i--; j++;','j++; i--;'),('int i, j;','int j, i;'),('(d + h) >> 1','(h + d) >> 1'),('(h + d) >> 1','(d + h) >> 1'),('i != j','j != i'),('j != i','i != j'),('int i, j;','const int g = h; int i, j;'),('int i, j;','const int g = d; int i, j;'),
    ('if (j >= h) break; d = j;','if (h > j) d = j; else break;'),('if (j < h) d = j; else break;','if (j >= h) break; d = j;'),('if (j < h) d = j; else break;','if (h <= j) break; d = j;'),('j++; }','++j; }')):
    if x in f: add(f.replace(x,y,1))
  for x in list(A[:1]):
    add(x.replace('{ __asm__(""); j++; }','j++;')); add(x.replace('while (l(m, a[i])) i--;','while (l(m, a[i])) { __asm__(""); i--; }')); add(re.sub(r'while \(l\(a\[j\], m\)\) j\+\+;','while (l(a[j], m)) { __asm__(""); j++; }',x))
    add(x.replace('do { while','do { __asm__(""); while')); 
    m=re.search(r'\{ T& x = a\[i\]; T e = x; x = a\[j\]; a\[j\] = e; \}',x)
    if m:
      for y in ('{ T e = a[i]; a[i] = a[j]; a[j] = e; }','{ T* x = a + i; T* y = a + j; T e = *x; *x = *y; *y = e; }','{ T& x = a[i]; T& y = a[j]; T e = x; x = y; y = e; }','sr(a[i], a[j]);'): add(x.replace(m[0],y))
    m=re.search(r'\{ T\* x = a \+ i; T\* y = a \+ j; T e = \*x; \*x = \*y; \*y = e; \}',x)
    if m:
      for y in ('{ T e = a[i]; a[i] = a[j]; a[j] = e; }','{ T& x = a[i]; T e = x; x = a[j]; a[j] = e; }','sr(a[i], a[j]);'): add(x.replace(m[0],y))
  return A
def mk(V,p):
  n=['xg']+['l%d'%k for k in range(1,N)]+['xg']; o=''
  for k in range(N-1,-1,-1):
    b=V[k].replace(PR%'xg','@@').replace('xg(',n[k+1]+'(').replace('@@',PR%n[k]); o+=('static inline ' if k else '')+b
  x=t[:q]+o+t[e:]; return x.replace('#include "wkc2.h"','#include "wkc2.h"\n'+''.join('extern int pad%d;'%i for i in range(p)),1)
def go(z):
  V,p=z; gmk.init(a,T0)
  try: return orq.score(gmk.TG,gmk.comp(gmk.Y,mk(V,p),swp.FL)),V,p
  except Exception: return 9e9,V,p
T0=swp.full(mk([f]*N,0))
if __name__=='__main__':
  P=Pool(int(os.environ.get('NP','3'))); random.seed(int(os.environ.get('SEED','3')))
  s,V,p=go(([f]*N,0)); V=list(V); print('start',s,flush=True); rn=0; seen=set()
  bs=s;best=(V[:],p)
  while s and rn<int(os.environ.get('RD','30')):
    C=[]
    for k in range(N):
      for y in alts(V[k])[1:]: W=V[:];W[k]=y;C.append((W,p))
    for r in range(0,60): C.append((V,r))
    C=[c for c in C if (tuple(c[0]),c[1]) not in seen]; random.shuffle(C)
    for c in C: seen.add((tuple(c[0]),c[1]))
    if not C: break
    R=sorted(P.imap_unordered(go,C,8),key=lambda r:r[0]); rn+=1
    if R[0][0]>=bs:
      V=best[0][:]; p=best[1]; near=[]
      for k in range(N):
        for y in alts(V[k])[1:]: W=V[:];W[k]=y;near.append((W,p))
      Q=sorted(P.imap_unordered(go,near,8),key=lambda r:r[0])[:int(os.environ.get('PQ','70'))]
      C=[]
      for x in range(len(Q)):
        for z in range(x):
          W=V[:]; ks=[]
          for r in (Q[x],Q[z]):
            for k in range(N):
              if r[1][k]!=V[k]: ks.append(k); W[k]=r[1][k]
          if len(set(ks))==2: C.append((W,p))
          elif len(set(ks))==1:
            k=ks[0]
      for r in range(0,40):
        for x in Q[:25]: C.append((list(x[1]),r))
      C=[c for c in C if (tuple(c[0]),c[1]) not in seen]; random.shuffle(C)
      for c in C: seen.add((tuple(c[0]),c[1]))
      if not C: break
      R=[]; 
      for r in P.imap_unordered(go,C,8):
        R.append(r)
        if r[0]==0: break
      R.sort(key=lambda r:r[0]); print('pairs',len(C),R[0][0],flush=True)
    s,V,p=R[0]; V=list(V); print(rn,len(C),s,p,flush=True)
    if s<bs: bs=s;best=(V[:],p);open(S+'/lvd_%s.cpp'%a,'w').write(mk(V,p))
  if bs==0: open(S+'/hp/so_%s.cpp'%a,'w').write(mk(*best)); print('EXACT')
  P.terminate(); os._exit(0)
