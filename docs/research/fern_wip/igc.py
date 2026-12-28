from hv1 import *; from cds import *; import re, itertools
b=open(S+'/hp/igb.cpp').read(); init('00d11bc0',b)
nl=re.search(r'(long|int|unsigned long) nx\([^)]*\) const .*? return (\(long\))?i; \}',b).group(0); fl=re.search(r'long fi\(\) const \{.*? return i; \}',b).group(0)
g=re.search(r'void\* gk\(.*? \} void\* gv\(.*? \}',b).group(0); lp=re.search(r'for \([^;]*i = m_16.*?\) \{',b).group(0); okb=re.search(r'bool ok\([^)]*\) const \{[^}]*\} \}; struct Pm \{',b).group(0); print(lp,okb,g,nl,fl,sep='\n')
J=[]
W='for (; i <= m_h; i++) if ((int)m_d[i].k != -1) break;'
for ity in ('int','long','unsigned long','u32'):
  for rty in ('long','int','Du*','unsigned long'):
    for lt in ('long','int','Du*','unsigned long'):
      for aty in ('int','long','unsigned long','Du*'):
        n='%s nx(%s j) const { %s i = (%s)j; ++i; for (; %si <= m_h; i++) if ((int)m_d[i].k != -1) break; return (%s)i; }'%(rty,lt,ity,ity,'' if ity=='int' else '(int)',rty)
        f='%s fi() const { %s i = 0; for (; %si <= m_h; i++) if ((int)m_d[i].k != -1) break; return (%s)i; }'%(rty,ity,'' if ity=='int' else '(int)',rty)
        G='void* gk(%s i) const { return m_d[%s].k; } void* gv(%s i) const { return m_d[%s].v; }'%(aty,'i' if aty!='Du*' else '(int)i',aty,'i' if aty!='Du*' else '(int)i')
        L='for (%s i = (%s)m_16.fi(); ((const Pb&)m_16).ok((%s)i); i = (%s)m_16.nx(i)) {'%(lt,lt,'long',lt)
        x=b.replace(nl,n).replace(fl,f).replace(g,G).replace(lp,L).replace(okb,'bool ok(long i) const { return (int)i <= m_h; } }; struct Du; struct Pm {').replace('gv(i)','gv((%s)i)'%aty).replace('gk(i)','gk((%s)i)'%aty)
        J.append((x,(ity,rty,lt,aty)))
ev(J,out='hp/igc',top=6)
