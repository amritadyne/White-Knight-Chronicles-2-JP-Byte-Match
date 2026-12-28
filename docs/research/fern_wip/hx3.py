from hx1 import *
L=t[t.index('for (int i = 0; i < m_8.n'):t.index(' m_32 = c; }')]
b=t.replace(L,'aa(m_8); aa(m_20);').replace('Pd::Pd(','static inline void aa(Ar<RO*>& a) { for (int i = 0; i < a.n; i++) { if (a[i]) a[i]->addr(); } }\nPd::Pd(')
I='RO* m; '
V=[]
for n,x in (('0',[]),('cc',[(' : m_44(u) { m_8 = a; m_20 = b;',' : m_8(a), m_20(b), m_44(u) {'),('  Ar() :','  Ar(const Ar& o) : d(0), n(0), c(0x80000000) { *this = o; }\n  Ar() :')]),
  ('sz',[('i < a.n','i < a.size()')]),('nn',[('i < a.n','i < a.size()'),('if (a[i]) a[i]->addr();','RO* p = a[i]; if (p) p->addr();')])):
  for a,ar in perms(): V.append((n+a,*x,ar))
  V.append((n+'b',*x,(' m_44(u)',' m_44(u)')))
if __name__=='__main__': go('00fc85f0',b,V,m=60)
