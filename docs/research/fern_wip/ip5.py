from hv1 import *; import itertools
b=open(S+'/hp/ip3.cpp').read(); init('00f38c28',b)
i=b.index('  template <int R> void frt'); j=b.index('\n',i)+1; old=b[i:j]
TB=['{ Rw& w = m_28[r]; w.n++; *(void**)p = w.h; w.h = p; }','{ m_28[r].ad(p); }','{ Rw* const w = &m_28[r]; const int k = w->n; void* const o = w->h; w->n = k + 1; *(void**)p = o; w->h = p; }','{ m_28[r].ad2(p); }','{ Rw& w = m_28[r]; w.n++; Fe* const f = (Fe*)p; f->m_n = (Fe*)w.h; w.h = p; }']
F=['if (m_28[r].n >= m_24) { put(r, p, c); } else %s','if (m_28[r].n < m_24) %s else { put(r, p, c); }','if (m_24 > m_28[r].n) %s else { put(r, p, c); }','if (fl(r)) { put(r, p, c); } else %s','if (m_28[r].n >= m_24) { put(r, p, c); return; } %s']
T2=re.search(r'struct T \{.*?\n',b).group(0); C1='struct Ct { u32 a[8]; void operator delete(void* p) { TT->fr(11, p, 32); } };'
DL=[(T2,C1)]
DL.append((T2.replace('TT->fr(2, p, 13)','dls(p, 24, 13)'),C1.replace('TT->fr(11, p, 32)','dls(p, 32, 32)')))
DL.append((T2.replace('TT->fr(2, p, 13)','gi().fr(2, p, 13)'),C1.replace('TT->fr(11, p, 32)','gi().fr(11, p, 32)')))
LL=['for (int i = 0; i < M.size(); i++) { X* p = M[i]; if (p) delete p; }','for (int i = 0; i < M.n; i++) delete M[i];','for (int i = 0; i < M.size(); i++) delete M[i];','for (int i = 0; i < M.n; i++) { X* const p = M.d[i]; delete p; }']
LO=lambda k:' void c1() { %s } void c2() { %s } '%(LL[k].replace('M','m_0').replace('X','Ct'),LL[k].replace('M','m_c').replace('X','T'))
lo=re.search(r' void c1\(\) \{.*?(?=~T\(\))',T2).group(0)
DT=['~T() { if (!m_0.lk()) { c1(); c2(); } }','~T() { if ((m_0.c & 0x40000000) == 0) { c1(); c2(); } }','~T() { cx(); } void cx() { if ((m_0.c & 0x40000000) == 0) { c1(); c2(); } }','~T() { if ((m_0.c & 0x40000000) == 0) { L1 L2 } }']
J=[]
b=b.replace('struct Rw { void* h; int n; };','struct Fe { Fe* m_n; }; struct Rw { void* h; int n; void ad(void* p) { n++; *(void**)p = h; h = p; } void ad2(void* p) { const int k = n + 1; void* const o = h; n = k; *(void**)p = o; h = p; } };').replace('#define TM TT','#define TM TT\nstatic inline TN& gi() { return *TT; } static inline int rw(int n) { return n <= 24 ? 2 : 11; } static inline void dls(void* p, int n, int c) { TT->fr(rw(n), p, c); }')
for a,q,d,l,z in itertools.product(range(5),range(5),range(3),range(4),range(4)):
  n='  bool fl(int r) const { return m_28[r].n >= m_24; } void fr(int r, void* p, int c) { %s } };\n'%(F[q]%TB[a])
  t2=DL[d][0].replace(DT[0],DT[z]).replace(lo,LO(l)); 
  if z==3: t2=t2.replace('L1',LL[l].replace('M','m_0').replace('X','Ct')).replace('L2',LL[l].replace('M','m_c').replace('X','T'))
  J.append((b.replace(old,n).replace(T2,t2).replace(C1,DL[d][1]),(a,q,d,l,z)))
import random; random.seed(1); random.shuffle(J); print(len(J))
from collections import Counter
def f(j):
  try: O=comp('_ZN1TD1Ev',j[0],gmk.FL); return (cnt(gmk.NT,nz(O)),cnt(gmk.TG,O),len(O),j[1])
  except Exception as e: return (9999,0,0,j[1])
import gmk,time; R=[]; E=time.time()+100
with ThreadPoolExecutor(4) as p:
  for k in range(0,len(J),64):
    if time.time()>E: break
    R+=list(p.map(f,J[k:k+64]))
R.sort(); print(len(R),Counter(r[2] for r in R).most_common(8))
for r in R[:8]: print(r)
D=dict((n,x) for x,n in J); open(S+'/hp/ip5.cpp','w').write(D[R[0][3]]); show(D[R[0][3]],w=150)
