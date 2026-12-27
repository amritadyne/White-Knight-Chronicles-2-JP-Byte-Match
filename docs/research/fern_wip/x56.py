from alt2 import R
import re,itertools
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
z=open(K%'00c90108').read()
f0=re.search(r'inline void fu\(int r, void\* p, Cl cl\) \{.*?l\.put\(p\); \}',z).group(0)
dx0=re.search(r'inline void dx\(void\* p, int n, Cl cl\) \{.*?\} \} ?void|inline void dx\(.*?(?=void dc\()',z).group(0)
print(f0); print(dx0)
for a in ('00c90108','00c8f930','00c90708','00c90408'):
    s=open(K%a).read()
    f=re.search(r'inline void fu\(int r, void\* p, Cl cl\) \{.*?l\.put\(p\); \}',s).group(0)
    dx=re.search(r'inline void dx\(.*?(?=void dc\()',s).group(0)
    V=[]
    ar=re.search(r'Fe\* a\[4\]; ',f0).group(0)
    for g in (f0,f0.replace('(void**)a, c,','(void**)&a[0], c,'),f0.replace('Fe* a[4]','void* a[4]').replace('(void**)a','a'),f0.replace('m_4->fr((void**)a, c,','void** q = (void**)a; m_4->fr(q, c,'),f0.replace('Fe* a[4];','Fe* a[4]; void** q = (void**)a;').replace('m_4->fr((void**)a,','m_4->fr(q,'),
       f0.replace('for (int i = 0; i < c; i++) a[i] = l.get();','l.gn((void**)a, c);'),f0.replace('for (int i = 0; i < c; i++) a[i] = l.get();','l.gn((void**)a, c);').replace('Fe* a[4]','void* a[4]').replace('(void**)a','a')):
        for h in (g,g.replace('const int sz = m_176[r]; ','').replace('sz','m_176[r]') if 'const int sz' in g else g.replace('{ if (m_36','{ const int sz = m_176[r]; if (m_36').replace('m_176[r], cl','sz, cl')):
            V.append(h)
    U=[dx,dx0,'inline void dx(void* p, int n, Cl cl) { if (p) { if (n <= 8192) { const int r = rw(n); if (m_40[r].m_4 < m_36) m_40[r].put(p); else fu(r, p, cl); } else m_4->de(p, n, cl); } } ']
    gn='void gn(void** a, int c) { for (int i = 0; i < c; i++) a[i] = get(); } void put(void* q)'
    s2=s.replace(f,'@F').replace(dx,'@X').replace('void put(void* q)',gn,1)
    out=[s2.replace('@F',v).replace('@X',u) for v in V for u in U]
    R(a,[(s,out)])
