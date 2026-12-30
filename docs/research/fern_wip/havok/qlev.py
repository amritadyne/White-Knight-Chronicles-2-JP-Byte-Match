# qlev.py ADDR LEVELS 'TYPE T decl' 'LESS(a,b)' 'GREATER form' [T|R] [pads]: quicksort with each inlined level written out; coordinate descent over per-level options
import os,sys,random; S=os.environ['S']; sys.path[:0]=[S]
from multiprocessing import Pool
import gmk,swp,orq
a,N,D,L,G=sys.argv[1:6]; N=int(N); LT=sys.argv[6] if len(sys.argv)>6 else ''
SW=['{ T& x = a[i]; T e = x; x = a[j]; a[j] = e; }','{ T t = a[i]; a[i] = a[j]; a[j] = t; }','sw(a, i, j);','{ T e = a[j]; a[j] = a[i]; a[i] = e; }']
LP=['int i, j; do { i = h; j = d; { T m = a[(d + h) >> 1]; IN } if (d < i) RR(a, d, i, l); d = j; } while (j < h);',
 'int i, j; do { i = h; j = d; { T m = a[(d + h) >> 1]; IN } if (d < i) RR(a, d, i, l); d = j; } while (h > j);',
 'int i, j; T m; do { j = d; i = h; m = a[(d + h) >> 1]; IN if (d < i) RR(a, d, i, l); d = j; } while (d < h);',
 'T m; int i, j; begin: m = a[(d + h) >> 1]; i = h; j = d; IN if (d < i) RR(a, d, i, l); if (j >= h) return; d = j; goto begin;',
 'const int e = h; int i, j; do { i = e; j = d; { T m = a[(d + e) >> 1]; IN } if (d < i) RR(a, d, i, l); d = j; } while (e > j);',
 'const int e = h; int i, j; do { i = e; j = d; { T m = a[(d + e) >> 1]; IN } if (d < i) RR(a, d, i, l); d = j; } while (j < e);',
 'int j, i; do { i = h; j = d; { T m = a[(d + h) >> 1]; IN } if (d < i) RR(a, d, i, l); d = j; } while (h > j);',
 'int i = h, j = d; do { { T m = a[(d + h) >> 1]; IN } if (d < i) RR(a, d, i, l); d = j; i = h; } while (d < i);',
 'int j, i; do { i = h; j = d; { T m = a[(d + h) >> 1]; IN } if (i > d) RR(a, d, i, l); d = j; } while (j < h);']
LP+=['const int e = h; int j, i; do { j = d; i = e; { T m = a[(d + e) >> 1]; IN } if (d < i) RR(a, d, i, l); d = j; } while (e > j);','const int e = h; int i, j; do { i = e; j = d; { T m = a[(d + e) >> 1]; IN } if (i > d) RR(a, d, i, l); d = j; } while (e > j);','const int e = h; int i, j; do { i = e; j = d; { T m = a[(d + e) >> 1]; IN } if (d < i) RR(a, d, i, l); __asm__("" : "+r"(j)); d = j; } while (e > j);','const int e = h; int j; int i; do { j = d; i = e; { T m = a[(d + e) >> 1]; IN } if (d < i) RR(a, d, i, l); d = j; } while (j < e);','int j, i; do { j = d; i = h; { T m = a[(d + h) >> 1]; IN } if (d < i) RR(a, d, i, l); d = j; } while (h > j);','const int e = h; int j, i; do { i = e; j = d; { T m = a[(d + e) >> 1]; IN } if (d < i) RR(a, d, i, l); d = j; } while (e > j);']
A1=['while (LL(a[j], m)) j++;','while (GG(m, a[j])) j++;','while (LL(*(a + j), m)) j++;','T* q; while (q = &a[j], LL(*q, m)) j++;','while (LL(a[j], m)) { __asm__(""); j++; }']
A2=['while (LL(m, a[i])) i--;','while (GG(a[i], m)) i--;','while (LL(m, *(a + i))) i--;','T* z; while (z = &a[i], LL(m, *z)) i--;','while (LL(m, a[i])) { __asm__(""); i--; }','while (GG(a[i], m)) { __asm__(""); i--; }']
CO=['do { AC if (i >= j) { if (i != j) { SW } i--; j++; } } while (j <= i);','do { AC if (j <= i) { if (j != i) { SW } j++; i--; } } while (i >= j);','do { AC if (i >= j) { if (i != j) { SW } i--; j++; } } while (i >= j);','do { AC if (j <= i) { if (i != j) { SW } i--; j++; } } while (j <= i);','for (;;) { AC if (i < j) break; if (i != j) { SW } i--; j++; if (i < j) break; }']
OP=[len(LP),len(A1),len(A2),len(CO),len(SW)]
def mk(v,p=0):
  n=['xg']+['l%d'%k for k in range(1,N)]+['xg']; o=[]
  for k in range(N-1,-1,-1):
    x=v[k]; b=LP[x[0]].replace('IN',CO[x[3]]).replace('AC',A1[x[1]]+' '+A2[x[2]]).replace('SW',SW[x[4]]).replace('RR',n[k+1])
    o.append(('static inline ' if k else '')+'void %s(T* a, int d, int h, Ls l) { %s }'%(n[k],b))
  return '#include "wkc2.h"\n'+''.join('extern int pad%d;'%q for q in range(p))+D+'\nstruct Ls { %s };\nstatic inline bool LL(const T& a, const T& b) { return %s; }\nstatic inline bool GG(const T& a, const T& b) { return %s; }\nstatic inline void sw(T* a, int i, int j) { T* x = a + i; T* y = a + j; T e = *x; *x = *y; *y = e; }\nvoid xg(T* a, int d, int h, Ls l) __asm__("xg");\n%s\n// as .xg %s\n'%(LT,L,G,'\n'.join(o),a)
mk0=mk
def mk(v,p=0):
  t=mk0(v,p); y=os.environ.get('LTY')
  if y:
    i=t.index('struct Ls {'); j=t.index('static inline void sw('); t=t[:i]+y+'\n#define LL(a, b) l(a, b)\n#define GG(a, b) l(b, a)\n'+t[j:]
  return t
def go(q):
  v,p=q; gmk.init(a,T0)
  try: return orq.score(gmk.TG,gmk.comp(gmk.Y,mk(v,p),swp.FL)),v,p
  except Exception: return 9e9,v,p
T0=swp.full(mk([[0]*5]*N))
if __name__=='__main__':
  P=Pool(int(os.environ.get('NP','3'))); random.seed(5); sd=[]
  import itertools
  U=[tuple([x]*N) for x in itertools.product(*map(range,OP))]; random.shuffle(U); U=[tuple([x]*N) for x in ((3,0,4,0,0),(2,0,4,0,0),(3,0,0,0,2),(4,0,0,0,2),(0,0,0,0,0),(1,0,0,0,1))]+U[:int(os.environ.get('U','700'))]
  B=min(P.imap_unordered(go,[(u,0) for u in U],8)); print('uniform',B[0],B[1][0],flush=True)
  if os.environ.get('V'):
    v0=eval(os.environ['V']); B=go((v0,0))
  v=list(B[1]); s=B[0]; p=int(os.environ.get('P0','0'))
  if p: s=go((tuple(v),p))[0]
  while s:
    C=[]
    for k in range(N):
      for o in range(5):
        for x in range(OP[o]):
          if x!=v[k][o]: w=list(v); y=list(w[k]); y[o]=x; w[k]=tuple(y); C.append((tuple(w),p))
    R=min(P.imap_unordered(go,C,8))
    if R[0]>=s:
      C=[(tuple(v),q) for q in range(200) if q!=p]; R=min(P.imap_unordered(go,C,8),key=lambda z:z[0])
      if R[0]>=s:
        # stalled: random double/triple changes
        import time
        if s>int(os.environ.get('MAXS','600')): break
        ok=0
        for _ in range(int(os.environ.get('RND','12'))):
          C=[]
          for _ in range(240):
            w=[list(x) for x in v]
            for _ in range(random.choice((2,2,3))):
              k=random.randrange(N); o=random.choice((0,0,1,2,3,4)); w[k][o]=random.randrange(OP[o])
            C.append((tuple(map(tuple,w)),random.choice((p,p,random.randrange(120)))))
          R=min(P.imap_unordered(go,C,8),key=lambda z:z[0])
          if R[0]<s: ok=1; break
        if not ok: break
    s,v,p=R[0],list(R[1]),R[2]; print(s,v,p,flush=True); open(S+'/ql_%s.cpp'%a,'w').write(mk(v,p))
  if s==0: open(S+'/hp/so_%s.cpp'%a,'w').write(mk(v,p)); print('EXACT',a)
  P.terminate()
