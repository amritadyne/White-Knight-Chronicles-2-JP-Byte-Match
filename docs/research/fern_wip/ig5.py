from ig4 import *
print('=====')
b=[s for s,n in J if n=='lng'][0]; init('00d11bc0',b); J=[(b,'0')]
ln_f='long fi() const { int i = 0; %s return i; }'%W; assert ln_f in b
okl='bool ok(long i) const { return (int)i <= m_h; }'; nl=re.search(r'long nx\(long j\) const .*? return i; \}',b).group(0); 
lp2='for (long i = m_16.fi(); m_16.ok(i); i = m_16.nx(i)) {'
gc='const u64 t = m_28.g(m_16.gv(i), 0); if (t && ((const Ti*)(u32)t)->m_8) ((const Ti*)(u32)t)->m_8(m_16.gk(i));'; assert gc in b
TT_=['const Ti* const t = (const Ti*)m_28.g2(m_16.gv(i), 0); if (t && t->m_8) t->m_8(m_16.gk(i));','const Ti* const t = m_28.g3(m_16.gv(i), 0); if (t && t->m_8) t->m_8(m_16.gk(i));','const u64 t = m_28.g(m_16.gv(i), 0); if (t) { void (*f)(void*) = ((const Ti*)(u32)t)->m_8; if (f) f(m_16.gk(i)); }','const long long t = m_28.g(m_16.gv(i), 0); if (t != 0) { const Ti* p = reinterpret_cast<const Ti*>((unsigned long)t); if (p->m_8) p->m_8(m_16.gk(i)); }']
OKS=['bool ok(const long& i) const { return (int)i <= m_h; }','static bool okh(int h, int i) { return i <= h; } bool ok(long i) const { return okh(m_h, i); }','hkBool ok(long i) const { return (int)i <= m_h; }','bool ok(long i) const { const Pm& q = *this; return (int)i <= q.m_h; }','bool ok(long i) const { return i <= (long)m_h; }','bool ok(long i) const { return *(const long*)&m_h >= i; }','bool ok(long i) const { return (u32)i <= (u32)m_h; }']
S28=re.search(r'struct Sm \{',b).group(0)
x=b.replace(S28,S28+' u32 g2(const void* k, u64 d) const __asm__("fn_01056a54"); const Ti* g3(const void* k, u64 d) const __asm__("fn_01056a54");')
for ti,t_ in enumerate([gc]+TT_):
  for oi,o in enumerate([okl]+OKS):
    y=x.replace(gc,t_).replace(okl,o); J.append((y,(ti,oi)))
    J.append((y.replace(lp2,'for (long i = m_16.fi(); m_16.ok(i); m_16.nr(i)) {').replace(okl,okl).replace('void* gk(','void nr(long& i) const { i = nx(i); } void* gk('),(ti,oi,'nr')))
    J.append((y.replace(lp2,'for (long i = beg(); ok2(i); i = nxt(i)) {').replace(' void f1()',' long beg() { return m_16.fi(); } bool ok2(long i) { return m_16.ok(i); } long nxt(long i) { return m_16.nx(i); }\n void f1()'),(ti,oi,'w')))
ev(J,out='hp/ig5',top=8); s=open(S+'/hp/ig5.cpp').read(); show(s)
