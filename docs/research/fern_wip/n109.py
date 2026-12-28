import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
a=sys.argv[1]; s=open(S+'/q_%s_ptr.cpp'%a).read()
A=[l for l in s.split('\n') if 'inline void quickSortRecursive' in l][0]
D='T m __attribute__((aligned(16)));'; I='m = a[(d + h) >> 1];'
J=[]
al=' __attribute__((aligned(16)))'
hl='template <class T> struct Bx { T v; Bx() {} Bx(const T& t) : v(t) {} operator const T&() const { return v; } }; template <class T> struct Un { union { T v; u32 u; }; }; template <class T> struct Ar { T v[1]; }; template <class T> static inline T ge(const T& t) { return t; } template <class T> static inline T gv(T t) { return t; } template <class T, class L> static inline bool lt(L l, const T& x, const T& y) { return l(x, y); } template <class T, class L> static inline bool lv(L l, T x, T y) { return l(x, y); }\n'
for d,i,u in (('Bx<T> m;',I,'m'),('Bx<T> m;','m.v = a[(d + h) >> 1];','m.v'),('struct { T v; } m;','m.v = a[(d + h) >> 1];','m.v'),('Un<T> m;','m.v = a[(d + h) >> 1];','m.v'),('Ar<T> m;','m.v[0] = a[(d + h) >> 1];','m.v[0]'),('T m;','m = ge(a[(d + h) >> 1]);','m'),('T m;','m = gv(a[(d + h) >> 1]);','m'),('T m;','const T& q = a[(d + h) >> 1]; m = q;','m'),('T m0;','m0 = a[(d + h) >> 1]; T m = m0;','m'),('T m0;','m0 = a[(d + h) >> 1]; const T& m = m0;','m'),('','T m = a[(d + h) >> 1];','m'),('','const T m = a[(d + h) >> 1];','m'),('u32 m;','m = (u32)a[(d + h) >> 1];','(T)m'),('','Bx<T> m(a[(d + h) >> 1]);','m'),('T* mp;','mp = &a[(d + h) >> 1]; T m = *mp;','m'),('T m[1];','m[0] = a[(d + h) >> 1];','m[0]')):
  for aa in ('',al):
    for lw in range(3):
      f=['less(X, Y)','lt<T>(less, X, Y)','lv<T>(less, X, Y)'][lw]
      dd=d[:-1]+aa+';' if d else ''
      if aa and not d: continue
      b=A.replace(D,dd).replace(I,i).replace('less(a[j], m)',f.replace('X','a[j]').replace('Y',u)).replace('less(m, a[i])',f.replace('X',u).replace('Y','a[i]'))
      J.append((s.replace(A,hl+b),(d,i[:24],aa[-5:],lw)))
      J.append((s.replace(A,hl+b.replace('(T* a, int d, int h, L less) {','(T* a, int d, int h, L less) { ').replace('int i, j; ','').replace('do { j = d; i = h;','do { int j = d; int i = h;').replace('d = j; }','if (0) ; d = j; }')),(d,i[:24],aa[-5:],lw,'in')))
R=run(a,'quickSortRecursive',J,HF,8)
