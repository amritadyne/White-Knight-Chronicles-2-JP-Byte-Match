from hj import *
from hk1 import HKV,O1
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
def both(s,a): return [(s.replace('C1E','C2E').replace('D1E','D2E'),a)]
if '1' in W: # constraint instance dtor
    go('00dea398','._ZN2CID1Ev','''enum AT { A0 = 0, A22 = 22, AMAX = 0x7fff@{am} }; struct Md { u16 m_id; u16 p[7]; u16 m_size; u16 q; Md* m_next; void del() { @{de} } @{ty2} gt() const { return (@{ty2})m_id; }}; static inline bool im(int t) { return t > 22; } static inline bool im2(@{ty2} t) { return t > A22; } struct SA { void** d; u16 n; @{ty} c; ~SA() { if (@{t}) TM->deallocateChunk(d, @{sz}, 24); } };
struct CI : hkReferencedObject { u32 m_8; hkReferencedObject* m_12; Md* m_16; hkReferencedObject* m_20; hkReferencedObject* m_24; int m_28; SA m_32; virtual ~CI(); virtual void c0(); void f() __asm__("fn_00df0110"); };
struct At { u16 m_id; @{ty2} gt() const { return (@{ty2})m_id; } bool is() const { return gt() > 22; } }; static inline void da3(At* a) { while (@{w3}) { Md* n = (Md*)a; a = (At*)n->m_next; n->del(); } } static inline void da4(At* a) { while (@{w3}) { Md* n = (Md*)a; At* x = (At*)n->m_next; n->del(); a = x; } }
static inline void da(Md* m) { while (@{w}) { Md* n = m->m_next; TM->deallocateChunk(m, m->m_size, 44); m = n; } }
static inline void da2(Md* m) { while (@{w}) { Md* n = m; m = m->m_next; TM->deallocateChunk(n, n->m_size, 44); } }
CI::~CI() { @{f} if (m_20) m_20->removeReference(); if (m_24) m_24->removeReference(); @{dm} if (m_12) m_12->removeReference(); }''',dict(O1,de=['TM->deallocateChunk(this, m_size, 44);','Md* p = this; TM->deallocateChunk(p, p->m_size, 44);'],dm=['if (m_16) da2(m_16);','if (m_16) da3((At*)m_16);','if (m_16) { At* a = (At*)m_16; while (@{w3}) { Md* n = (Md*)a; a = (At*)n->m_next; n->del(); } }','if (m_16) da4((At*)m_16);','if (At* a = (At*)m_16) { while (@{w3}) { Md* n = (Md*)a; a = (At*)n->m_next; n->del(); } }'],w3=['a->is()','im(a->m_id)','a->gt() > 22'],ty2=['int','AT'],am=['',', AN = -1'],f=['f();'],ty=['u16','s16'],t=['(s16)c >= 0','(c & 0x8000) == 0','!(c & 0x8000)'],sz=['(c & 0x3fff) * 4','(c & 0x3fff) * sizeof(void*)'],w=['im(m->m_id)','(int)m->m_id > 22','im2(m->gt())','m->gt() > 22']),T,both('._ZN2CID1Ev','00dea688'),hk=HKV)
