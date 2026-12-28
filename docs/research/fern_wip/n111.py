import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
import time
a=sys.argv[1]; random.seed(int(os.environ.get('SEED','1'))); s=open(S+'/ee_10.cpp').read().replace('00ee1f48',a)
A=[l for l in s.split('\n') if 'inline void quickSortRecursive' in l][0]; W=[l for l in s.split('\n') if 'static inline void sw(' in l][0]
T=bat.target(a)
O=dict(
 sw=['template <class T> static inline void sw(T* a, int i, int j) { T* x = a + i; T* y = a + j; T e = *x; *x = *y; *y = e; }','template <class T> static inline void sw(T* a, int i, int j) { T e = a[i]; a[i] = a[j]; a[j] = e; }','template <class T> static inline void sw(T* a, int i, int j) { T& x = a[i]; T& y = a[j]; T e = x; x = y; y = e; }','template <class T> static inline void sw1(T& x, T& y) { T e = x; x = y; y = e; }\ntemplate <class T> static inline void sw(T* a, int i, int j) { sw1(a[i], a[j]); }'],
 ar=['template <class T> struct Ar { T v[1]; };','template <class T> struct Ar { T v[1]; Ar() {} };','template <class T> struct Ar { T v[1]; int z; };','template <class T> struct Ar { union { T v[1]; char c[sizeof(T)]; }; };','template <class T> struct Ar { T v[2]; };','template <class T> struct Ar { T v[1]; T& operator()() { return v[0]; } };'],
 al=['Ar<T> m;','Ar<T> m __attribute__((aligned(16)));'],
 hd=['(T* a, int d, int h, L less) {','(T* a, int d0, int h, L less) { int d = d0;','(T* a, int d, int h0, L less) { int h = h0;','(T* a, int d0, int h0, L less) { int d = d0; int h = h0;','(T* const a, int d, int h, L less) {','(T* a, int d, int h, const L less) {'],
 dc=['int i, j;','int j, i;','int i; int j;','int i = h, j = d;'],
 ini=['j = d; i = h;','i = h; j = d;'],
 mid=['m.v[0] = a[(d + h) >> 1];','int k = (d + h) >> 1; m.v[0] = a[k];','m.v[0] = a[(h + d) >> 1];','new (&m.v[0]) T(a[(d + h) >> 1]);','T* p = a + ((d + h) >> 1); m.v[0] = *p;','const int k = (d + h) >> 1; m.v[0] = a[k];'],
 l1=['while (less(a[j], m.v[0])) j++;','while (less(a[j], m.v[0])) ++j;','for (; less(a[j], m.v[0]); j++) ;'],
 l2=['while (less(m.v[0], a[i])) i--;','while (less(m.v[0], a[i])) --i;'],
 c1=['if (i >= j) {','if (j <= i) {','if (i < j) break; {','if (j > i) break; {'],
 c2=['if (i != j)','if (j != i)'],
 st=['i--; j++;','j++; i--;','--i; ++j;'],
 w2=['while (i >= j);','while (j <= i);','while (!(i < j));'],
 r=['if (d < i)','if (i > d)'],
 rc=['quickSortRecursive(a, d, i, less);','quickSortRecursive<T, L>(a, d, i, less);','int e = i; quickSortRecursive(a, d, e, less);','quickSortRecursive(a, int(d), int(i), less);'],
 tl=['d = j; } while (d < h);','d = j; } while (h > d);','d = j; } while (j < h);','d = j; } while (h > j);','if (j >= h) break; d = j; } while (1);','if (h <= j) return; d = j; } while (1);'])
def mk(o):
    rc=o['rc']; rc='{ %s }'%rc
    b='template <class T, class L> inline void quickSortRecursive%s %s %s do { %s %s do { %s %s %s %s { sw(a, i, j); } %s }} %s %s %s %s }'%(o['hd'],o['dc'],o['al'],o['ini'],o['mid'],o['l1'],o['l2'],o['c1'],o['c2'],o['st'],o['w2'],o['r'],rc,o['tl'])
    x=s.replace(A,b).replace(W,o['sw']); x=re.sub(r'template <class T> struct Ar \{ T v\[1\]; \};',lambda _:o['ar'],x); return x
seen={}; k=[0]
def ev(o):
    ke=tuple(o.values())
    if ke in seen: return seen[ke]
    k[0]+=1
    try: q=swd.compf('quickSortRecursive',300+k[0]%200,mk(o),HF); v=bat.sc(T,q[1]) if q!='x' else 999
    except Exception: v=998
    seen[ke]=v; return v
c={n:v[0] for n,v in O.items()}; cs=ev(c); print('start',cs); b0=(cs,c); t0=time.time(); st=0; TL=float(os.environ.get('TL','100'))
while b0[0] and time.time()-t0<TL:
    L=[]
    for _ in range(6):
        d=dict(c)
        for n in random.sample(list(O),random.choice((1,2,3,4))): d[n]=random.choice(O[n])
        L.append(d)
    r=pool.map(ev,L); m=min(range(6),key=lambda i:(r[i],random.random()))
    if r[m]<=cs: cs=r[m]; c=L[m]; st=0
    else: st+=1
    if cs<b0[0]: b0=(cs,c); print(int(time.time()-t0),cs,{n:v for n,v in c.items() if v!=O[n][0]},flush=True); open(S+'/ee_best_%s.cpp'%a,'w').write(mk(c))
    if st>25: st=0; c={n:(random.choice(v) if random.random()<.4 else b0[1][n]) for n,v in O.items()}; cs=ev(c)
print(len(seen),b0[0])
