import l3; from l3 import *
from pure import pure
def tm(s,m):
    a=s
    if m&1: # comparator as a template functor
        a=re.sub(r'static inline bool lt\(const char\* a, const char\* b\) \{ (.*?) \}\n',r'template <class T> struct Ls { bool operator()(const T& x, const T& y) const { const char* a = x.p; const char* b = y.p; \1 } };\n',a)
        a=a.replace('lt(n->k.p, k.p)','Ls<Bf>()(n->k, k)').replace('lt(k.p, w->k.p)','Ls<Bf>()(k, w->k)').replace('lt(k.p, w.p->k.p)','Ls<Bf>()(k, w.p->k)')
    if m&2:
        a=a.replace('struct Nd { Nd *l, *p, *r; Bf k; Rx* v;','template <class K, class V> struct Nd_ { Nd_ *l, *p, *r; K k; V v;').replace('struct Tr {','template <class K, class V> struct Tr_ { typedef Nd_<K, V> Nd;').replace('Tr m;','Tr_<Bf, Rx*> m;').replace('const Bf& k)','const K& k)').replace('Rx* gt','V gt')
    return a
if __name__=='__main__':
  F.clear()
  for x in ('00b0ca50','00b0c244','00b217a4'):
   for c in ('0','1','2'):
    for f in 'abcd':
     for g in 'CF':
      for m in (0,2,3):
       if x!='00b0ca50' and m!=3: continue
       F.setdefault(x,[]).append((c+f+g+str(m),pure(tm(mk(x,int(c),f,'0',g),m))))
  flags(['-O3'])
  for x in F: go(x,F[x],10,60)
