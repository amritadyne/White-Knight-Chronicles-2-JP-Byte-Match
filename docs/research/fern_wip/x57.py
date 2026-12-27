from alt2 import R
import re,itertools
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
z=open(K%'00c90108').read()
f=re.search(r'inline void fu\(int r, void\* p, Cl cl\) \{.*?l\.put\(p\); \}',z).group(0)
lp=f[f.index('while (k > h)'):f.index(' l.put(p); }')]
c0='m_4->fr((void**)a, c, sz, cl);'
W=[]
for t in ('Me* me = m_4; me->fr((void**)a, c, sz, cl);','fx((void**)a, c, sz, cl);','fx(a, c, sz, cl);','fy(a, c, r, cl);','fy2(c, a, sz, cl);','(*m_4).fr((void**)a, c, sz, cl);','m_4->fr((void**)a, (int)c, (int)sz, (Cl)cl);','const int c2 = c; m_4->fr((void**)a, c2, sz, cl);','Fe** const q = a; m_4->fr((void**)q, c, sz, cl);','m_4->fr(vp(a), c, sz, cl);'):
    W.append(f.replace(c0,t))
W.append(f.replace(lp,'do2(l, k, h, sz, cl);'))
W.append(f.replace('int c = k - h; if (c > 4) c = 4; Fe* a[4];','Fe* a[4]; int c = k - h; if (c > 4) c = 4;'))
W.append(f.replace('int c = k - h; if (c > 4) c = 4; Fe* a[4];','Fe* a[4]; const int c = mn(k - h, 4);'))
W.append(f.replace('int c = k - h; if (c > 4) c = 4; Fe* a[4];','struct { Fe* a[4]; } b; Fe** a = b.a; int c = k - h; if (c > 4) c = 4;'))
W.append(f.replace('int c = k - h; if (c > 4) c = 4;','int c = 4; if (k - h < c) c = k - h;'))
W.append(f.replace('for (int i = 0; i < c; i++) a[i] = l.get();','int i = 0; while (i < c) { a[i] = l.get(); i++; }'))
W.append(f.replace('Fe* a[4];','Fe* a[4]; void** ap = (void**)a;').replace('m_4->fr((void**)a','m_4->fr(ap'))
pre='static inline void** vp(Fe** a) { return (void**)a; } static inline int mn(int a, int b) { return a < b ? a : b; } inline void fx(void** a, int c, int sz, Cl cl) { m_4->fr(a, c, sz, cl); } inline void fx(Fe** a, int c, int sz, Cl cl) { m_4->fr((void**)a, c, sz, cl); } inline void fy(Fe** a, int c, int r, Cl cl) { m_4->fr((void**)a, c, m_176[r], cl); } inline void fy2(int c, Fe** a, int sz, Cl cl) { m_4->fr((void**)a, c, sz, cl); } inline void do2(Fl& l, int k, int h, int sz, Cl cl) { '+lp+' } '
W=[pre+w for w in W]
R('00c90108',[(f,W),('virtual void fr(void** p, int n, int sz, Cl cl);',['virtual void fr(void** p, const int n, const int sz, Cl cl);'])])
import bat
