from iq3 import *
b=open(S+'/hp/iq3.cpp').read(); assert SV[0] in b
e=re.search(r'm_2c\.rx.*?0u\);',b).group(0); W=[]
def al(s): # reserve through a stored void*
  return s.replace('void rx(int k) {','void rx(int k) { AB* const a = this;').replace('if (cap() < k) rs(','if (cap() < k) a->rs(')
OUT=[e,'Ar<u32>& q = m_2c; q.rx((m_0->m_20 + 3) & ~3); q.ssv(m_0->m_20, 0u);','ini(m_2c, m_0);','ini2(&m_2c, m_0->m_20);','Ar<u32>* const q = &m_2c; q->rx((m_0->m_20 + 3) & ~3); q->ssv(m_0->m_20, 0u);','m_2c.al(m_0);']
hl='static inline void ini(Ar<u32>& q, const Cin* c) { q.rx((c->m_20 + 3) & ~3); q.ssv(c->m_20, 0u); } static inline void ini2(Ar<u32>* q, int n) { q->rx((n + 3) & ~3); q->ssv(n, 0u); }\n'
fr='extern "C" void rsf(void*, int, int) __asm__("fn_00c86700");\n'
RV=['void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }']; assert RV[0] in b
RV+=['void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rsf(this, k < c2 ? c2 : k, sizeof(T)); } }','void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; AB* const a = this; a->rs(k < c2 ? c2 : k, sizeof(T)); } }']
for i,o in enumerate(OUT):
  for j,r in enumerate(RV):
    for m in (0,1,2):
      x=b.replace(e,o).replace('struct Sw {',hl+'struct Sw {').replace('template <class T> struct Ar',fr+'template <class T> struct Ar',1).replace(RV[0],r)
      x=x.replace('void rx(int k) {','template <class C> void al(const C* c) { rx((c->m_20 + 3) & ~3); ssv(c->m_20, 0u); } void rx(int k) {',1)
      if m==1: x=x.replace('if (cap() < k) rs(k,','if (cap() < k) rsf(this, k,')
      if m==2: x=x.replace(SV[0],SV[0].replace('rv(k);','{ Ar& z = *this; z.rv(k); }'))
      W.append((x,(i,j,m)))
ev(W,out='hp/iq4',top=6); show(open(S+'/hp/iq4.cpp').read(),w=170)
