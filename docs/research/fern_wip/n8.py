from hj import *
from hk1 import HKV,O1
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
HKn=HKV.replace('hkBool(bool b) { m_bool = b; }','hkBool(bool b) @{_hb} @{_ha}'); O1=dict(O1,_hb=['{ m_bool = b; }',': m_bool(b) {}'],_ha=['','void operator=(bool b) { m_bool = b; }','hkBool& operator=(const bool& b) { m_bool = b; return *this; }']); RC=['{ m_referenceCount = 1; }',': m_referenceCount(1) {}']
def both(s,a): return [(s.replace('C1E','C2E').replace('D1E','D2E'),a)]
SK='''struct Skt; struct SRd : hkReferencedObject { @{x1} virtual void sr(); }; struct RA : @{rb} { Skt* m_s; @{ra} virtual ~RA() {} virtual void k(); };
struct SWr : hkReferencedObject { @{x2} virtual void sw(); }; struct WA : @{rw} { Skt* m_s; @{wa} virtual ~WA() {} virtual void k(); };
struct Skt : hkReferencedObject { RA m_r; WA m_w; Skt(); virtual ~Skt() @{sd} virtual void s(); static hkBool s_ok; static void (*s_fn)(); };
struct PS3 : Skt { int m_h; virtual ~PS3(); virtual void p(); };
extern "C" int fn_010584a8(int);
'''
SKo=dict(O1,rw=['hkReferencedObject','SWr'],x2=['','SWr() {}','virtual ~SWr() {}'],x1=['','SRd() {}','virtual ~SRd() {}'],rb=['hkReferencedObject','SRd'],ra=['','RA(Skt* s = 0) : m_s(s) {}','RA() : m_s(0) {}','RA() { m_s = 0; }'],wa=['','WA(Skt* s = 0) : m_s(s) {}','WA() : m_s(0) {}','WA() { m_s = 0; }'],sd=['{}'])
if '7' in W:
    go('00ca5674','._ZN3PS3D1Ev',SK+'PS3::~PS3() { @{B} }',dict(SKo,B=['if (m_h != -1) { fn_010584a8(m_h); m_h = -1; }','if (m_h != -1) { fn_010584a8(m_h); } m_h = -1;']),T,both('._ZN3PS3D1Ev','00ca5714'),hk=HKn)
if '8' in W:
    go('00ca4f24','._ZN3SktC1Ev',SK+'Skt::Skt() @{B0} { @{B} @{I} }',dict(SKo,B0=['',': m_r(), m_w()',': m_r(0), m_w(0)'],B=['m_r.m_s = this; m_w.m_s = this;','m_w.m_s = this; m_r.m_s = this;'],I=['if (!s_ok && s_fn) { s_fn(); s_ok = true; }','if (s_ok == false && s_fn != 0) { (*s_fn)(); s_ok = true; }','if (!s_ok) { if (s_fn) { s_fn(); s_ok = true; } }']),T,both('._ZN3SktC1Ev','00ca5004'),hk=HKn)
if '9' in W:
    go('00ca48ec','._ZN2SSC1EPKc','''struct SRd : hkReferencedObject { @{x1} virtual void sr(); }; struct SKR : SRd { @{m8a} @{x2} virtual void sk(); };
extern "C" @{ft} fn_00bcc110(const char*, const char*);
struct SS : SKR { @{m8b} @{fh} m_h; hkBool m_ok; SS(const char* n); virtual void ss(); }; static inline void st(hkBool& k, bool b) { k = b; }
SS::SS(const char* n) @{B}''',dict(O1,m8a=[''],m8b=['int m_8;'],fh=['void*','@{ft}'],ft=['void*','int'],x1=['','SRd() {}'],x2=['','SKR() {}'],
      B=[': m_8(-1), m_h(0), m_ok(true) { @{A} }',': m_ok(true) { m_8 = -1; @{A} }',': m_8(-1), m_ok(true) { @{A} }',': m_8(-1), m_ok(1) { @{A} }'],A=['hkBool& k = m_ok; m_h = fn_00bcc110(n, "rb"); k = m_h != 0;','m_h = fn_00bcc110(n, "rb"); hkBool& k = m_ok; k = m_h != 0;','m_h = fn_00bcc110(n, "rb"); st(m_ok, m_h != 0);','m_h = fn_00bcc110(n, "rb"); m_ok = m_h != 0;','m_h = fn_00bcc110(n, "rb"); m_ok = (m_h != 0);','m_h = fn_00bcc110(n, "rb"); m_ok = hkBool(m_h != 0);','m_ok = (m_h = fn_00bcc110(n, "rb")) != 0;','void* h = fn_00bcc110(n, "rb"); m_h = h; m_ok = h != 0;']),T,both('._ZN2SSC1EPKc','00ca49cc'),hk=HKn)
if '10' in W:
    go('00cf251c','._ZN2PTC1EP2PD','''struct PD : hkReferencedObject {}; struct OUT_ : hkReferencedObject { virtual void a(); }; struct PM { int m[@{ms}]; void ct() __asm__("fn_00cb8350"); @{pc} };
struct MM { hkArray<void*> m_a; PM m_i; int m_l; @{mm} }; struct PT : OUT_ { PD* m_d; MM m_12; PM m_40; int m_52; PT(PD* d); virtual void b(); };
PT::PT(PD* d) @{B}''',dict(O1,ms=['3'],pc=['PM() { ct(); }','PM() __asm__("fn_00cb8350");'][:1],mm=['MM() : m_l(-1) {}','MM() { m_l = -1; }'],B=[': m_d(d) { m_52 = 0; m_d->addReference(); }',': m_d(d), m_52(0) { m_d->addReference(); }']),T,both('._ZN2PTC1EP2PD','00cf28b0'),hk=HKn)
if '11' in W:
    go('00cf90f8','._ZN2TRC1EPvS0_S0_','''static inline void* al(int n, int c) { return TM->allocateChunk(n, c); } static inline char* al2(int n) { return (char*)TM->allocateChunk(n * sizeof(char), 24); } struct Str { char* s; int n; int c; @{sc} }; struct PP { const Str* p; }; static inline PP pp(const Str& s) { PP p = {&s}; return p; } struct SM { int m[3]; void ct(@{ma}) __asm__("fn_01056a94"); @{mc} };
struct Cl { @{ct} find(const char*) const __asm__("fn_00c93828"); }; extern const Cl g_c;
struct TR { @{ct} m_0; void* m_4; Str m_8; Str m_20; void* m_32; void* m_36; SM m_40; TR(void* a, void* b, void* c); };
TR::TR(void* a, void* b, void* c) @{B}''',dict(O1,ma=['PP s','long s'],mc=['SM(const Str& s) { @{mp} }'],mp=['PP p; p.p = &s; ct(p);','PP p = {&s}; ct(p);','ct(pp(s));'],mi=[', m_40(m_20)'],ct=['const void*','int'],al=['TM->allocateChunk(1, 24)','al(1, 24)','al2(1)'],sc=['Str() { char* p = (char*)@{al}; s = p; n = 1; c = 1; p[0] = 0; }','Str() { s = (char*)@{al}; n = 1; c = 1; s[0] = 0; }','Str() { s = (char*)@{al}; c = 1; n = 1; s[0] = 0; }','Str() : s(0), n(0), c(0) { s = (char*)@{al}; c = 1; n = 1; s[0] = 0; }','Str() { s = (char*)@{al}; s[0] = 0; n = 1; c = 1; }'],
      B=[': m_4(a), m_32(b), m_36(c)@{mi} { m_0 = g_c.find("Type"); }',': m_4(a)@{mi} { m_32 = b; m_36 = c; m_0 = g_c.find("Type"); }']),T,both('._ZN2TRC1EPvS0_S0_','00cf91f8'),hk=HKn)
if '12' in W:
    go('00e5f7e8','._ZN2CDD1Ev','''struct CI { u32 z[16]; hkReferencedObject* a; hkReferencedObject* b; hkReferencedObject* c; u32 p; }; struct CCD : hkReferencedObject { virtual void x(); virtual ~CCD() {} };
struct CD : CCD { u32 z[@{nz}]; hkArray<CI> m_i; virtual ~CD(); virtual void y(); };
CD::~CD() { @{Q} @{F} }''',dict(O1,F=['for (int i = 0; i < @{A}.getSize(); i++) { @{R} }','int i = 0; while (i < @{A}.m_size) { @{R} ++i; }','int i; for (i = 0; i < @{A}.m_size; ++i) { @{R} }'],nz=['4'],Q=['','hkArray<CI>& q = m_i;'],A=['m_i','q'],R=['@{r1}','CI& c = @{A}[i]; if (c.a) c.a->removeReference(); if (c.b) c.b->removeReference(); if (c.c) c.c->removeReference();'],r1=['if (@{A}.m_data[i].a) @{A}.m_data[i].a->removeReference(); if (@{A}.m_data[i].b) @{A}.m_data[i].b->removeReference(); if (@{A}.m_data[i].c) @{A}.m_data[i].c->removeReference();','if (@{A}[i].a) @{A}[i].a->removeReference(); if (@{A}[i].b) @{A}[i].b->removeReference(); if (@{A}[i].c) @{A}[i].c->removeReference();','if (@{A}[i].a != 0) { @{A}[i].a->removeReference(); } if (@{A}[i].b != 0) { @{A}[i].b->removeReference(); } if (@{A}[i].c != 0) { @{A}[i].c->removeReference(); }']),T,both('._ZN2CDD1Ev','00e5f918'),hk=HKn)
if '13' in W:
    go('00e5da78','._ZN3CCIC1EP3CCD','''struct CCD : hkReferencedObject {}; struct hkpConstraintInstance : hkReferencedObject { int m_8; CCD* m_data; int m_16; void* m_20; void* m_24; u32 z[7]; hkpConstraintInstance(int); virtual void a(); };
struct CCI; struct hkpAction : hkReferencedObject { void* m_8; void* m_12; u32 m_16; void* m_20; @{hb} virtual void ap(); }; struct Act : hkpAction { CCI* m_i; @{ac} virtual void k(); void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 42)); b->m_memSizeAndFlags = (u16)n; return b; } };
struct CCI : hkpConstraintInstance { hkArray<void*> m_a; Act* m_act; CCI(CCD* d); virtual void b(); };
CCI::CCI(CCD* d) : hkpConstraintInstance(1) { @{B} }''',dict(O1,hb=['hkpAction(u32 u = 0) : m_8(0), m_12(0), m_16(u), m_20(0) {}','hkpAction() : m_8(0), m_12(0), m_16(0), m_20(0) {}','hkpAction(u32 u = 0) : m_8(0), m_12(0), m_16(u) { m_20 = 0; }'],ac=['Act(CCI* i) : m_i(i) {}','Act(CCI* i) { m_i = i; }','Act(CCI* i) : hkpAction(0), m_i(i) {}'],B=['m_data = d; d->addReference(); m_20 = 0; m_24 = 0; m_act = new Act(this);','m_data = d; m_data->addReference(); m_20 = 0; m_24 = 0; m_act = new Act(this);','m_data = d; m_data->addReference(); m_20 = m_24 = 0; m_act = new Act(this);','m_data = d; m_data->addReference(); m_24 = 0; m_20 = 0; m_act = new Act(this);']),T,both('._ZN3CCIC1EP3CCD','00e5db54'),hk=HKn)
