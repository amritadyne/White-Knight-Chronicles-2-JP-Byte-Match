from hv1 import *; from cds import *; import re
b=open(S+'/hp/ig7.cpp').read()
nl=re.search(r'long nx\(long j\) const .*? return i; \}',b).group(0); print(nl)
lp=re.search(r'for \(long i = m_16.*?\) \{',b).group(0); okb='bool ok(long i) const { return (int)i <= m_h; } }; struct Pm {'; assert okb in b
W='for (; i <= m_h; i++) if ((int)m_d[i].k != -1) break;'
NX=['long nx(long j) const { int i = (int)j + 1; %s return i; }'%W,'long nx(long j) const { int i; for (i = (int)j + 1; i <= m_h; i++) if ((int)m_d[i].k != -1) break; return i; }','long nx(long j) const { int i = 1 + (int)j; %s return i; }'%W,'long nx(long j) const { long i = j; for (++i; (int)i <= m_h; i++) if ((int)m_d[i].k != -1) break; return i; }','long nx(long j) const { j = j + 1; int i = j; %s return i; }'%W,'long nx(long j) const { int i = (int)j; for (i++; i <= m_h; ++i) { if ((int)(m_d + i)->k != -1) break; } return (long)i; }','int nx(long j) const { int i = (int)j; ++i; %s return i; }'%W,'long nx(int i) const { ++i; %s return i; }'%W,'long nx(int j) const { int i = j; for (++i; i <= m_h; i++) if ((int)m_d[i].k != -1) break; return i; }','long nx(int j) const { int i; for (i = j + 1; i <= m_h; i++) if ((int)m_d[i].k != -1) break; return i; }','unsigned long nx(long j) const { int i = (int)j; for (++i; i <= m_h; i++) if ((int)m_d[i].k != -1) break; return i; }']
LP=[lp.replace('for (long i','for (int i'),lp.replace('for (long i','for (unsigned long i'),lp.replace('i = m_16.nx(i)','m_16.nr(i)')]+['for (long i = m_16.fi(); ((const Pb&)m_16).ok(i); i = (long)m_16.nx((int)i)) {']
OK=['bool ok(int i) const { return i <= m_h; } }; struct Pm {','bool ok(long i) const { return m_h >= (int)i; } }; struct Pm {','bool ok(unsigned long i) const { return (int)i <= m_h; } }; struct Pm {']
G=re.search(r'void\* gk\(.*? \} void\* gv\(.*? \}',b).group(0); print(G)
GS=['void* gk(long i) const { return m_d[(int)i].k; } void* gv(long i) const { return m_d[(int)i].v; }','void* gk(long i) const { return m_d[i].k; } void* gv(long i) const { return m_d[i].v; }']
b=b.replace(G,G+' void nr(long& i) const { i = nx(i); }')
s=cds('00d11bc0',b,[('nx',nl,NX),('lp',lp,LP),('ok',okb,OK),('g',G+' void nr',[g+' void nr' for g in GS])],secs=90,out='hp/ig8'); show(s); raw(s,n=0,m=40)
