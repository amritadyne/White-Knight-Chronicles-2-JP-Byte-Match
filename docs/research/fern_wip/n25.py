from hj import *
from hk1 import HKV,O1
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
TM3='''struct TM3 { u32 z[9]; int m_max; struct FL { void* head; int cnt; void put(void* p) { void** q = (void**)p; cnt++; *q = head; head = q; } } m_free[40]; void full(int row, void* p, int c) __asm__("fn_00c8e590");
  void fr(int row, void* p, int c) { @{fr} } };
'''
FR=['if (m_free[row].cnt >= m_max) full(row, p, c); else m_free[row].put(p);','if (m_free[row].cnt < m_max) m_free[row].put(p); else full(row, p, c);']
def both(s,a): return [(s.replace('C1E','C2E').replace('D1E','D2E'),a)]
if '1' in W: # ext mesh dtor
    go('00d83d40','._ZN2EMD1Ev','''struct La { virtual ~La() {} virtual void l0(); }; struct Lz { u32 z8[2]; };
struct Sh : hkReferencedObject, Lz { virtual void h0(); };
struct SC : Sh, La { u32 z20[40]; virtual void c0(); };
struct Sq { u32 z[5]; hkReferencedObject** m_20; int m_24; u16 m_28; hkBool m_30; ~Sq() { for (int i = 0; i < m_24; i++) m_20[i]->removeReference(); if (m_30) TM->deallocateChunk(m_20, @{e4}, 40); } @{hd} };
struct EM : SC { void* m_180; int m_n1; hkBool m_188, m_189; Sq* m_192; int m_n2; hkArray<u16> m_200; virtual ~EM(); virtual void m0(); void in() { @{b} } };
EM::~EM() { @{B} }''',dict(O1,e4=['m_24 * 4','m_24 * sizeof(void*)'],hd=[''],b=['']  ,B=['@{L} if (m_188) TM->freeStack(m_180); if (m_189) TM->freeStack(m_192);'],L=['for (int i = 0; i < m_n2; i++) { m_192[i].~Sq(); }','for (int i = 0; i < m_n2; i++) { Sq& s = m_192[i]; s.~Sq(); }','for (int i = 0; i < m_n2; ++i) { Sq& s = m_192[i]; for (int j = 0; j < s.m_24; j++) s.m_20[j]->removeReference(); if (s.m_30) TM->deallocateChunk(s.m_20, @{e5}, 40); }'],e5=['s.m_24 * 4']),T,both('._ZN2EMD1Ev','00d84788'),hk=HKV)
if '2' in W: # spu job thread pool dtor
    go('00ca9ea0','._ZN2SPD1Ev',TM3+'''struct Q0 { void q() const __asm__("fn_00c97520"); };
struct ST { u32 z[10]; ~ST() __asm__("fn_00cd8650"); void operator delete(void* p) { ((TM3*)TM)->fr(4, p, 22); } }; struct SB { u32 z[4]; ~SB() __asm__("fn_00cb6928"); void operator delete(void* p) { ((TM3*)TM)->fr(1, p, @{c1}); } };
struct JP : hkReferencedObject { virtual ~JP() {} virtual void j0(); };
struct SP : JP { hkReferencedObject* m_8; int m_12; u32 z[3]; SB* m_28; u32 z32; ST* m_36[6]; virtual ~SP(); virtual void p0(); };
SP::~SP() { ((Q0*)m_8)->q(); m_8->removeReference(); for (int i = 0; i < m_12; i++) { @{d} } delete m_28; }''',dict(O1,fr=FR,c1=['1'],d=['delete m_36[i];','if (m_36[i]) delete m_36[i];','ST* t = m_36[i]; delete t;']),T,both('._ZN2SPD1Ev','00caa250'),hk=HKV)
