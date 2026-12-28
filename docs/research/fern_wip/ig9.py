from hv1 import *; from cds import *; import re
b=open(S+'/hp/ig8.cpp').read()
nl=re.search(r'(long|int|unsigned long) nx\([^)]*\) const .*? return (\(long\))?i; \}',b).group(0); print(nl)
NX=[]
for d in ('m_d[i].k','(m_d + i)->k','(i + m_d)->k','(&m_d[0] + i)->k','(*(Pe*)(i * 8 + (int)m_d)).k','(*(Pe*)((int)m_d + i * 8)).k','(*(Pe*)((char*)m_d + i * 8)).k','((void**)m_d)[i * 2]','ek(i)','el(i).k','m_d[(u32)i].k','m_d[(long)i].k'): NX.append(nl.replace('m_d[i].k',d))
h=nl[:nl.index('for (++i')] if 'for (++i' in nl else None
if h:
  NX+=[h+'const Pe* e = &m_d[++i]; for (; i <= m_h; i++, e++) if ((int)e->k != -1) break; return i; }',h+'const Pe* e = m_d + i; for (++i; i <= m_h; i++) { ++e; if ((int)e->k != -1) break; } return i; }',h+'do { ++i; } while (i <= m_h && (int)m_d[i].k == -1); return i; }',h+'const Pe* const d = m_d; for (++i; i <= m_h; i++) if ((int)d[i].k != -1) break; return i; }']
b=b.replace('void* gk(','void* ek(int i) const { return m_d[i].k; } const Pe& el(int i) const { return m_d[i]; } void* gk(',1)
g=re.search(r'void\* gk\(.*? \} void\* gv\(.*? \}',b).group(0)
GS=[g.replace('m_d[i].k','(i + m_d)->k'),g.replace('m_d[i].v','(i + m_d)->v'),g.replace('m_d[i].k','(i + m_d)->k').replace('m_d[i].v','(i + m_d)->v'),g.replace('m_d[i].k','el(i).k').replace('m_d[i].v','el(i).v')]
s=cds('00d11bc0',b,[('nx',nl,NX),('g',g,GS)],secs=40,out='hp/ig9'); raw(s,n=0,m=40)
