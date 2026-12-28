from hv1 import *; import itertools
s=open(S+'/hp/kh2b.cpp').read(); init('00fc5218',s); J=[]
s=s.replace('struct Ov;','template <class T> struct Ax { T* d; int n, c; T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } }; struct Ov;',1).replace('Sh** m_20; char q[8]; int* m_32; char r[8];','Ax<Sh*> m_20; Ax<int> m_32;')
i=s.index('for (int i = 0'); e=s.index('switch (o->ty())')
P0=['if (m_32[i] - 1 < 0) continue; Sh* s = m_20[m_32[i] - 1];','const int& r = m_32[i]; if (r - 1 < 0) continue; Sh* s = m_20[r - 1];','if (!(m_32[i] - 1 >= 0)) continue; Sh* s = m_20[m_32[i] - 1];','const int j = m_32[i]; if (j - 1 < 0) continue; Sh* s = m_20[j - 1];','Sh* s = at(m_32[i] - 1);','const Lk l = m_32_[i]; if (!l.ok()) continue; Sh* s = m_20[l.ix()];','Ix k(m_32[i]); if (!k.ok()) continue; Sh* s = m_20[k.v];','Ix k = Ix(m_32[i]); if (k.v < 0) continue; Sh* s = m_20[k.v];']
P1=['if (!s) continue; Ov* o = s->m_12; if (!o) continue; ','if (s == 0 || s->m_12 == 0) continue; Ov* o = s->m_12; ','if (!s) continue; Ov* const o = s->m_12; if (o == 0) continue; ','Ov* o = s ? s->m_12 : 0; if (!o) continue; ']
L=['for (int i = 0; i < n; i++) { ','for (int i = 0; i != n; i++) { ','for (long i = 0; i < n; i++) { ']
for (a,p),(b,q),(c,l) in itertools.product(enumerate(P0),enumerate(P1),enumerate(L)):
  t=s[:i]+l+p+' '+q+s[e:]
  t=t.replace('struct Hd {','struct Ix { int v; Ix(int j) : v(j - 1) {} bool ok() const { return v >= 0; } }; struct Lk { int j; int ix() const { return j - 1; } bool ok() const { return ix() >= 0; } }; struct Hd {').replace('void f();','void f(); Sh* at(int k) { return k < 0 ? 0 : m_20[k]; }')
  if a==5: t=t.replace('Ax<int> m_32;','Ax<Lk> m_32_;')
  J.append((t,(a,b,c)))
ev(J,out='hp/kh5',top=8); raw(open(S+'/hp/kh5.cpp').read(),n=0,m=30)
