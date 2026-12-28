import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
a=sys.argv[1]; s=open(S+'/q_%s_ptr.cpp'%a).read()
A=[l for l in s.split('\n') if 'inline void quickSortRecursive' in l][0]
W=[l for l in s.split('\n') if 'static inline void sw(' in l][0]
J=[]
sws=[W,'template <class T> static inline void sw(T* a, int i, int j) { T e = a[i]; a[i] = a[j]; a[j] = e; }','template <class T> static inline void sw(T* a, int i, int j) { T e(a[i]); a[i] = a[j]; a[j] = e; }','template <class T> static inline void sw(T* a, int i, int j) { T& x = a[i]; T& y = a[j]; T e = x; x = y; y = e; }','template <class T> static inline void sw1(T& x, T& y) { T e = x; x = y; y = e; }\ntemplate <class T> static inline void sw(T* a, int i, int j) { sw1(a[i], a[j]); }','template <class T> static inline void sw(T* a, int i, int j) { T* x = a + j; T* y = a + i; T e = *y; *y = *x; *x = e; }']
ms=['T m __attribute__((aligned(16)));','T m;','register T m;']
ma=['m = a[(d + h) >> 1];','m = a[(h + d) >> 1];','int k = (d + h) >> 1; m = a[k];','m = *(a + ((d + h) >> 1));']
ls=['while (less(a[j], m)) j++; while (less(m, a[i])) i--;','while (less(a[j], m)) { j++; } while (less(m, a[i])) { i--; }','while (less(*(a + j), m)) ++j; while (less(m, *(a + i))) --i;','for (; less(a[j], m); j++) ; for (; less(m, a[i]); i--) ;','T* p; while (p = a + j, less(*p, m)) j++; while (less(m, a[i])) i--;']
ds=['int i, j;','int j, i;']
os_=['j = d; i = h;','i = h; j = d;']
for w in sws:
 for m in ms:
  for q in ma:
   for l in ls:
    for d in ds:
     for o in os_:
      J.append((s.replace(W,w).replace(A,A.replace('T m __attribute__((aligned(16)));',m).replace('m = a[(d + h) >> 1];',q).replace(ls[0],l).replace('int i, j;',d).replace('j = d; i = h;',o)),(sws.index(w),m[-14:],q,ls.index(l),d,o)))
random.seed(2); random.shuffle(J); print(len(J)); run(a,'quickSortRecursive',J[:700],HF,6)
