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
struct SC : Sh, La { u32 z20[40]; '''+VF('c',14)+''' };
struct Sq { u32 z[5]; hkReferencedObject** m_20; int m_24; u16 m_28; hkBool m_30; u32 z32[8]; ~Sq() { for (int i = 0; i < m_24; i++) m_20[i]->removeReference(); if (m_30) TM->deallocateChunk(m_20, @{e4}, 40); } @{hd} void un() { for (int i = 0; i < m_24; ++i) m_20[i]->removeReference(); if (m_30) TM->deallocateChunk(m_20, m_24 * 4, 40); } };
struct EM : SC { void* m_180; int m_n1; hkBool m_188, m_189; Sq* m_192; int m_n2; hkArray<u16> m_200; virtual ~EM(); virtual void m0(); void in() { @{b} } };
EM::~EM() { @{B} }''',dict(O1,e4=['m_24 * 4','m_24 * sizeof(void*)'],hd=[''],b=['']  ,B=['@{L} if (m_188) TM->freeStack(m_180); if (m_189) TM->freeStack(m_192);'],L=['for (int i = 0; i < m_n2; i++) m_192[i].un();','for (int i = 0; i < m_n2; i++) { m_192[i].~Sq(); }','for (int i = 0; i < m_n2; i++) { Sq& s = m_192[i]; s.~Sq(); }','for (int i = 0; i < m_n2; ++i) { Sq& s = m_192[i]; for (int j = 0; j < s.m_24; j++) s.m_20[j]->removeReference(); if (s.m_30) TM->deallocateChunk(s.m_20, @{e5}, 40); }'],e5=['s.m_24 * 4']),T,both('._ZN2EMD1Ev','00d84788'),hk=HKV)
if '2' in W: # spu job thread pool dtor
    go('00ca9ea0','._ZN2SPD1Ev',TM3+'''struct Q0 { void q() const __asm__("fn_00c97520"); };
struct ST { u32 z[10]; ~ST() __asm__("fn_00cd8650"); void operator delete(void* p) { ((TM3*)TM)->fr(4, p, 22); } }; struct SB { u32 z[4]; ~SB() __asm__("fn_00cb6928"); void operator delete(void* p) { ((TM3*)TM)->fr(1, p, @{c1}); } };
struct JP : hkReferencedObject { virtual ~JP() {} virtual void j0(); };
struct SP : JP { hkReferencedObject* m_8; int m_12; u32 z[3]; SB* m_28; u32 z32; ST* m_36[6]; virtual ~SP(); virtual void p0(); };
SP::~SP() { ((Q0*)m_8)->q(); m_8->removeReference(); for (int i = 0; i < m_12; i++) { @{d} } delete m_28; }''',dict(O1,fr=FR,c1=['1'],d=['delete m_36[i];','if (m_36[i]) delete m_36[i];','ST* t = m_36[i]; delete t;']),T,both('._ZN2SPD1Ev','00caa250'),hk=HKV)

if '3' in W: # semaphore busy wait dtor
    go('00cb6928','._ZN2BWD1Ev','#include <ppu_intrinsics.h>\n'+"""
@{sc}
struct hkOstream : hkReferencedObject { void* m_w; hkOstream(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream() __asm__("fn_00ca29f0"); hkOstream& operator<<(const char* s) __asm__("fn_00ca2abc"); hkOstream& operator<<(int s) __asm__("fn_00ca3030"); };
struct hkErrStream : hkOstream { hkErrStream(char* b, int n) @{eb} virtual void e0(); };
struct Er : hkBaseObject { """+VF('e',1)+""" virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er* g_err_01558b94;
extern "C" void* fn_00cd8bfc(); extern "C" int fn_01059288(void* s, u8 p);
struct BW { u8 m_p; u32 m_4; u32 m_8; u32 m_12; ~BW(); };
BW::~BW() { int p = m_p; int e = @{ca}; if (e) { char buf[512]; hkErrStream os(buf, 512); os << "cellSpursDetachLv2EventQueue failed: " << e << ", hkSpuUtil unable to detach from port " << (int)p; if (g_err_01558b94->message(3, 0xc37d7b1f, buf, "Thread/Semaphore/Ps3/hkPs3SemaphoreBusyWait.cpp", 102)) { __asm__ volatile("tw 31,1,1"); } } s1(m_8, 137); s1(m_8, 135); s2(m_12, 0, 129); }""",dict(O1,ca=['fn_01059288(fn_00cd8bfc(), p)'],eb=[': hkOstream(b, n) {}','__asm__("fn_00c9ace8");'],sc=['static inline int s1(u64 a, int k) { register u64 p1 __asm__("3") = a; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }\nstatic inline int s2(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }']),T,both('._ZN2BWD1Ev','00cb6cc8'),hk=HKV)
