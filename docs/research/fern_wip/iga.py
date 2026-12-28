from hv1 import *; from cds import *; import re
b=open(S+'/hp/ig8.cpp').read(); init('00d11bc0',b)
f1=re.search(r' void f1\(\) \{.*',b).group(0); print(f1); m=re.search(r'const Ti\* const t = [^;]*;.*?\);(?= \})',f1).group(0); print(m)
D='((const Pm&)m_16)'
B=['const void* v = m_16.gv(i); const Ti* const t = (const Ti*)m_28.g2(v, 0); if (t && t->m_8) t->m_8(m_16.gk(i));',
'const void* v = m_16.gv(i); const Ti* const t = (const Ti*)m_28.g2(v, 0); if (t && t->m_8) { void* k = m_16.gk(i); t->m_8(k); }',
'const Ti* const t = (const Ti*)m_28.g2(m_16.gv(i), 0); if (t && t->m_8) { void* const k = m_16.gk(i); t->m_8(k); }',
'const Ti* const t = (const Ti*)m_28.g2(m_16.gv(i), 0); if (t) { void (*f)(void*) = t->m_8; if (f) f(m_16.gk(i)); }',
'const Ti* const t = (const Ti*)m_28.g2(m_16.gv(i), 0); if (t) t->fin(m_16.gk(i));',
'const Ti* const t = ty(m_16.gv(i)); if (t && t->m_8) t->m_8(m_16.gk(i));','const Ti* const t = ty(m_16.gv(i)); if (t) t->fin(m_16.gk(i));',
'const Ti* const t = (const Ti*)m_28.g2(m_16.gv(i), 0); if (t != 0 && t->m_8 != 0) (*t->m_8)(m_16.gk(i));',
'fi1(m_16.gk(i), m_16.gv(i));','void* k = 0; const Ti* const t = (const Ti*)m_28.g2(m_16.gv(i), 0); if (t && t->m_8) { k = m_16.gk(i); t->m_8(k); }']
x=b.replace('void (*m_8)(void*);','void (*m_8)(void*); void fin(void* k) const { if (m_8) m_8(k); }').replace(' void f1()',' const Ti* ty(const void* v) { return (const Ti*)m_28.g2(v, 0); } void fi1(void* k, const void* v) { const Ti* const t = ty(v); if (t && t->m_8) t->m_8(k); }\n void f1()')
g=re.search(r'void\* gk\(.*? \} void\* gv\(.*? \}',b).group(0)
GG=[g]+[g.replace('m_d[i].k',a).replace('m_d[i].v',c) for a,c in (('m_d[i].k','(i + m_d)->v'),('((void**)m_d)[i * 2]','((void**)m_d)[i * 2 + 1]'),('*(void**)((int)m_d + i * 8)','*(void**)((int)m_d + i * 8 + 4)'),('*(void**)(i * 8 + (int)m_d)','*(void**)(i * 8 + (int)m_d + 4)'),('((Pe*)(void*)m_d)[i].k','((Pe*)(void*)m_d)[i].v'))]
LP=re.search(r'for \(.*?i = m_16.fi\(\).*?\) \{',f1).group(0)
LL=[LP,LP.replace('for (long i = m_16.fi();','long i = m_16.fi(); for (;'),LP.replace('for (int i = m_16.fi();','int i = m_16.fi(); for (;')]
nl=re.search(r'(long|int|unsigned long) nx\([^)]*\) const .*? return (\(long\))?i; \}',b).group(0)
NN=[nl,nl.replace('int i = (int)j; for (++i;','int i = (int)j; i++; for (;'),nl.replace('int i = (int)j; for (++i; i','int i = (int)j; const int h = m_h; for (++i; i').replace('i <= m_h','i <= h')]
J=[(x.replace(m,q).replace(g,h).replace(LP,l).replace(nl,n),(B.index(q) if q in B else -1,GG.index(h),LL.index(l),NN.index(n))) for q in [m]+B for h in GG for l in LL[:2] for n in NN]
ev(J,out='hp/iga',top=5)
