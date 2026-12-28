from ih1 import *; import re
AI='__attribute__((always_inline)) '
i=t.index('static inline void fe('); j=t.index('W::~W()')
def mk(o): 
  fe='static inline %svoid fe(const En& e) { const It8* const d = e.d; for (int i = 0; i < e.n; i++) TM->fst(d[i].n); TM->fst(d); TM->fst(e.nm); }\n'%AI
  B={'c':'Ca c(p, g_cls);','1':'''Hd h1(c, "declaredEnums"); { const Sa<En>& a = (const Sa<En>&)h1.ar(0); const int n = a.n; const En* d = a.d; for (int i = 0; i < n; i++) fe(d[i]); TM->fst(d); }''',
  '2':'''Hd h2(c, "declaredMembers"); { const Sa<Mb>& a = (const Sa<Mb>&)h2.ar(0); const int n = a.n; const Mb* d = a.d; for (int i = 0; i < n; i++) { const Mb& m = d[i]; const En* q = m.e; if (q && e.m.has(q) && e.m.get(q, 0)) { fe(*q); TM->fst(q); e.m.ins(q, 0); } TM->fst(m.nm); } TM->fst(d); }''',
  '3':'Hd h3(c, "defaults"); { void* const z = *h3.p(0); TM->fst(z); }','4':'Hd h4(c, "name"); { const char* const z = *h4.s(0); TM->fst(z); }'}
  return t[:i]+fe+'static inline '+AI+'void fr(El& e) { void* const p = e.p; '+' '.join(B[k] for k in 'c1234')+' TM->fst(p); }\n'+t[j:]
b=mk(0)
H1='bool has(const void* k) const { return fnd(k) <= h; }'
if __name__=='__main__':
  J=[(b,'0')]
  for n,h in (('a','bool has(const void* k) const { const int i = fnd(k); return i <= h; }'),('b','bool has(const void* k) const { return !(fnd(k) > h); }'),('c','hkBool has(const void* k) const { return fnd(k) <= h; }'),('d','bool ok_(int i) const { return i <= h; } bool has(const void* k) const { return ok_(fnd(k)); }')): J.append((b.replace(H1,h),n))
  J+=[(x.replace('{ fr(m_0[i]); m_0[i].m.~Pm(); }','{ El& z = m_0[i]; fr(z); z.m.~Pm(); }'),n+'z') for x,n in J]
  J+=[(x.replace('W::~W() {','static inline %svoid lp(Ar<El>& a) { for (int i = 0; i < a.n; i++) { fr(a[i]); a[i].m.~Pm(); } }\nW::~W() {'%AI).replace(x[x.index('W::~W() {'):x.index('// as .')],'W::~W() { lp(m_0); }\n'),n+'L') for x,n in J[:5]]
  J+=[(x.replace('W::~W() { for','W::~W() { El* const d_ = m_0.d; for').replace('fr(m_0[i])','fr(m_0[i])'),n+'q') for x,n in J[:5]]
  init('00d191a0',b); ev(J,out='hp/ih3'); s=open(S+'/hp/ih3.cpp').read(); show(s,w=170)
