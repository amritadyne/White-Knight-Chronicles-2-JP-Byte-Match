from ip1 import *; import bat
import gmk
FR=re.search(r'void fr\(int r, void\* p, int c\) \{.*?\n',t).group(0)
FRs=['void fr(int r, void* p, int c) { Rw& w = m_28[r]; if (w.n < m_24) { w.n++; *(void**)p = w.h; w.h = p; } else put(r, p, c); } };\n','void fr(int r, void* p, int c) { Rw* const w = &m_28[r]; const int m = m_24; if (w->n < m) { w->ad(p); } else put(r, p, c); } };\n']
b=t.replace('struct Rw { void* h; int n; };','struct Rw { void* h; int n; void ad(void* p) { const int k = n + 1; void* const o = h; n = k; *(void**)p = o; h = p; } };')
J=[]
D0=re.search(r'T::~T\(\) \{.*?\n',b).group(0); 
for i,f in enumerate(FRs):
  for inl in ('','inline '):
    for sp in (0,1):
      x=b.replace(FR,f).replace(D0,inl+D0)
      if sp: x=x.replace('for (int i = 0; i < m_0.n; i++) delete m_0[i]; for (int i = 0; i < m_c.n; i++) delete m_c[i];','cl();').replace('~T(); void operator','~T(); void cl() { for (int i = 0; i < m_0.n; i++) delete m_0[i]; for (int i = 0; i < m_c.n; i++) delete m_c[i]; } void operator')
      if inl: x=x.replace('// as','void mk_(void* p) { ((T*)p)->~T(); }\n// as')
      J.append((x,(i,inl,sp)))
init('00f38c28',J[0][0])
for x,n in J:
  for y in ('_ZN1TD1Ev','_ZN1TD2Ev'):
    try: O=comp(y,x,gmk.FL); print(n,y,cnt(gmk.NT,nz(O)),cnt(gmk.TG,O),len(O),len(gmk.TG))
    except Exception as e: print(n,y,str(e)[:40])
