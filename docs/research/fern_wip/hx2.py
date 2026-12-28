from hv1 import *; from cds import *
b='#include "wkc2.h"\n'+open(S+'/best/00e6e998.cpp').read()
R='rl(m_8); rl(m_44); rl(m_20); rl(m_32);'; assert R in b
init('00e6e998',b); 
RL=b[b.index('static inline void rl('):b.index(' PS::~PS()')]; print(RL)
rls=[RL,RL.replace('{ if (a[i]) a[i]->rr(); }','{ RO* const p = a[i]; if (p) p->rr(); }'),RL.replace('a.n = 0;','a.cl();'),'static inline void rl(Aq<RO*>& a) { const int n = a.n; for (int i = 0; i < n; i++) { if (a.d[i]) a.d[i]->rr(); } a.n = 0; }','static inline void rl(Aq<RO*>& a) { const int n = a.n; int i; for (i = 0; i < n; i++) { if (a[i]) a[i]->rr(); } a.n = 0; }']
s=cds('00e6e998',b,[('rl',RL,rls),('R',R,[R[:-10]+'rl(m_32); { Aq<RO*>& q = m_32; q.n = 0; }',R[:-10]+'{ const int n = m_32.n; for (int i = 0; i < n; i++) { if (m_32[i]) m_32[i]->rr(); } m_32.n = 0; }',R[:-10]+'{ Aq<RO*>& a = m_32; const int n = a.n; for (int i = 0; i < n; i++) { if (a[i]) a[i]->rr(); } a.n = 0; }']),
 ('D','~Aq() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); }',['~Aq() { if ((c & 0x80000000) == 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); }','~Aq() { fr(); } void fr() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); }','~Aq() { if (!(c < 0)) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); }','~Aq() { fr(); } void fr() { if ((c & 0x80000000) == 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); d = 0; c = 0x80000000; }'])],secs=60)
