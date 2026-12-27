from hj import *
from hk1 import HKV,O1
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
def both(s,a): return [(s.replace('C1E','C2E').replace('D1E','D2E'),a)]
VEC='''struct hkVector4 { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } };
'''
if '1' in W:
    go('00edf5f8','._ZN2ADD1Ev','''struct Ba : hkReferencedObject { u32 z[10]; virtual ~Ba() __asm__("fn_00e23344"); virtual void b0(); }; struct Mb { u32 z[3]; ~Mb() __asm__("fn_00cb8e40"); }; struct E112 { u32 z[28]; };
struct AD : Ba { hkArray<E112> m_48; Mb m_60; hkReferencedObject* m_72; virtual ~AD(); virtual void a0(); };
AD::~AD() { @{B} }''',dict(O1,B=['delete m_72;','if (m_72) delete m_72;','hkReferencedObject* p = m_72; delete p;']),T,both('._ZN2ADD1Ev','00edf8f4'),hk=HKV)
if '2' in W:
    go('00f408c4','._ZN2GPD1Ev','''struct La { virtual ~La() @{l1} virtual void l0(); }; struct WO; struct RB : hkReferencedObject { WO* m_w; void removeListener(La* l) __asm__("fn_00df2b08"); }; struct WO { hkBool removeEntity(RB* b) __asm__("fn_00e0a6d0"); };
struct Fl { @{ft} m; bool any(int k) const { return (m & k) != 0; } int get(int k) const { return m & k; } };
struct GP : hkReferencedObject, La { Fl m_12; RB* m_16; virtual ~GP(); '''+VF('g',6)+''' };
GP::~GP() { @{B} }''',dict(O1,l1=['{}'],ft=['s8','u8'],B=['if (m_16) { if (m_16->m_w) { m_16->m_w->removeEntity(m_16); if (@{C}) m_16->removeListener(this); } m_16->removeReference(); m_16 = 0; }','if (m_16) { WO* w = m_16->m_w; if (w) { w->removeEntity(m_16); if (@{C}) m_16->removeListener(this); } m_16->removeReference(); m_16 = 0; }'],C=['m_12.any(4)','m_12.get(4)','m_12.m & 4']),T,both('._ZN2GPD1Ev','00f409a0'),hk=HKV)
if '3' in W:
    go('00f47328','._ZN2VDC1Ev',VEC+'''
#define k0 1.0f
#define k1 30.0f
#define k2 10.0f
#define k3 0.1f
 struct M3 { hkVector4 a, b, c; void zero() { @{z3} } };
struct VD : hkReferencedObject { hkVector4 m_16; u8 m_32; M3 m_48; float m_96, m_100, m_104, m_108, m_112, m_116, m_120, m_124, m_128, m_132, m_136; hkArray<int> m_140, m_152; u32 z[55]; hkVector4 m_384; u8 m_400; VD(); virtual void v0(); };
VD::VD() { @{P} }''',dict(O1,z3=['a.zero(); b.zero(); c.zero();','(&a)[0].zero(); (&a)[1].zero(); (&a)[2].zero();'],P=Perm(['m_16.zero();','m_32 = 0;','m_48.zero();','m_96 = 0;','m_100 = 0;','m_104 = k0;','m_108 = 0;','m_112 = k2;','m_116 = k0;','m_120 = k0;','m_124 = k0;','m_128 = 0;','m_132 = k3;','m_136 = k1;','m_384.zero();','m_400 = 0;'])),T,both('._ZN2VDC1Ev','00f478e8'),hk=HKV)
if '4' in W:
    go('00f9dba0','._Z1fRK2VeS1_',"""struct Ve; static inline Ve mk(const Ve& a, const Ve& b); struct Ve { float x, y, z, w; void zero() { @{ct} } Ve() { @{ct} } Ve(const Ve& a, const Ve& b) { zero(); @{M} } @{cc} void mi(const Ve& a, const Ve& b) { @{M} } };
Ve f(const Ve& a, const Ve& b) { @{O} }""",dict(cc=['','Ve(const Ve& o) : x(o.x), y(o.y), z(o.z), w(o.w) {}'],M=['x = @{X}; y = @{Y}; z = @{ZZ}; w = @{WW};'.replace('@{X}','a.x < b.x ? a.x : b.x').replace('@{Y}','a.y < b.y ? a.y : b.y').replace('@{ZZ}','a.z < b.z ? a.z : b.z').replace('@{WW}','a.w < b.w ? a.w : b.w'),'if (a.x < b.x) x = a.x; else x = b.x; if (a.y < b.y) y = a.y; else y = b.y; if (a.z < b.z) z = a.z; else z = b.z; if (a.w < b.w) w = a.w; else w = b.w;'],O=['return Ve(a, b);','Ve r; r.mi(a, b); return r;','Ve r(a, b); return r;'],ct=['w = 0; x = 0; y = 0; z = 0;','x = 0; y = 0; z = 0; w = 0;','x = y = z = w = 0;','w = x = y = z = 0;'],),T,[('._Z1fRK2VeS1_','00f9dc28')][:0],hk='')
if '5' in W:
    go('00fe4ba8','._ZN2MDC1ERK7hkArrayIPK2CoEP2WO','''struct Bv { @{bv} u32 mi[3]; u8 a[4]; u32 mx[3]; u32 b; }; struct Co { u32 z[4]; s8 m_off; u8 z1[7]; u8 m_type; u8 z2[7]; Bv m_b; void* own() const { return (char*)this + m_off; } };
struct Ab { V4 a, b; }; struct Ent; struct WO { u32 z[29]; void* m_116; }; struct Ph : hkReferencedObject { '''+VF('p',3)+''' virtual void calc(Ab& a); };
extern "C" { void fn_01057814(Ph* p, Ab& a); void fn_01057824(void* s, Ent** e, int n); } struct Me : hkReferencedObject { virtual void m0(); };
struct MD : Me { const hkArray<const Co*>* m_c; MD(const hkArray<const Co*>& c, WO* w); virtual void m1(); };
MD::MD(const hkArray<const Co*>& c, WO* w) @{I} { @{L} }''',dict(O1,bv=['bool bad() const { return mi[0] > mx[0]; }','hkBool bad() const { return mi[0] > mx[0]; }','bool bad() const { return !(mi[0] <= mx[0]); }'],I=[': m_c(&c)'],L=['if (w) { for (int i = 0; i < @{q}->m_size; i++) { const Co* k = (*@{q})[i]; if (k->m_b.bad()) { @{X} } } }'],q=['m_c'],X=['if (k->m_type == 1) { Ent* e = (Ent*)k->own(); fn_01057824(w->m_116, &e, 1); } else { Ph* p = (Ph*)k->own(); Ab a; p->calc(a); fn_01057814(p, a); }','if (k->m_type != 1) { Ab a; Ph* p = (Ph*)k->own(); p->calc(a); fn_01057814(p, a); } else { Ent* e = (Ent*)k->own(); fn_01057824(w->m_116, &e, 1); }']),T,both('._ZN2MDC1ERK7hkArrayIPK2CoEP2WO','00fe4d28'),hk=HKV)

if '6' in W: # list of colliding pairs
    for ad,n in (('00e2b108',6),('00e2b4a8',8)):
        go(ad,'._Z1fPvR4Pair',"""struct Col; struct Hd { u32 id; s8 type; s8 off; void* own() const { return (char*)this + off; } };
struct Pt { virtual ~Pt(); """+VF('s',n)+""" virtual void add(Col* c); }; struct Col { const void* s; u32 k; const void* m; const void* p; s8 off; s8 pd[3]; Hd bp; void* own() const { return (char*)this + off; } };
struct Pair { Hd* a; Hd* b; };
static inline Pt* gp(Hd* h) { Col* c = static_cast<Col*>(h->own()); if (h->type == 2) return static_cast<Pt*>(c->own()); return 0; }
void f(void* t, Pair& p) { if (p.a->type == 2) { gp(p.a)->add(static_cast<Col*>(p.b->own())); } if (p.b->type == 2) { gp(p.b)->add(static_cast<Col*>(p.a->own())); } }""",{},T/3,[],hk='')
if '7' in W: # display serialize
    for ad,fl,op,b1,b2,b3,ini in (('00e7281c','float w',21,64,1,2,'V r; r.x = w; r.y = 0; r.z = 0; r.w = 0;'),('00e7348c','float w, float h',17,48,1,1,'V r; r.x = w; r.y = h; r.z = 0; r.w = 0;')):
        go(ad,'._ZN2CK1fEi'+'f'*(1+(op==17)),"""union U { V4 q; struct { float x, y, z, w; }; int i[4]; }; struct hkV { V4 q; @{hv} }; struct Sc { int a0, m_4, m_8, m_12; void add(int a, int b, int c) { @{ad} } hkArray<@{vt}> m_16; hkArray<int> m_28; int av(const @{vt}& v) { int i = m_16.m_size; m_16.pushBack(v); return i; } int aw(@{vt} v) { int i = m_16.m_size; m_16.pushBack(v); return i; } }; struct CK { u32 a; Sc* m_s; int f(int id, """+fl+"""); };
int CK::f(int id, """+fl+""") { @{A} @{E} @{C} return ix; }""",dict(O1,vt=['V4','hkV'],av=['av','aw'],hv=['','hkV() {} hkV(V4 v) : q(v) {} hkV(const hkV& o) : q(o.q) {} void operator=(const hkV& o) { q = o.q; }'],ad=['m_4 += a; m_8 += b; m_12 += c;','m_4 = m_4 + a; m_8 = m_8 + b; m_12 = m_12 + c;'],A=['m_s->m_28.pushBack(%d); m_s->m_28.pushBack(id & 255);'%op,'m_s->m_28.pushBack(%d); m_s->m_28.pushBack((u8)id);'%op],E=['U r; '+ini.replace('V r; ','')+' int ix = m_s->@{av}(@{vt}(r.q));','U r; '+ini.replace('V r; ','')+' @{vt} v = {r.q}; int ix = m_s->@{av}(v);','@{vt} v; { U r; '+ini.replace('V r; ','')+' *(V4*)&v = r.q; } int ix = m_s->@{av}(v);','int ix = m_s->m_16.getSize(); U r; '+ini.replace('V r; ','')+' m_s->m_16.pushBack(@{vt}(r.q));','U r; '+ini.replace('V r; ','')+' int ix = m_s->m_16.m_size; @{pp}','int ix = m_s->m_16.m_size; U r; '+ini.replace('V r; ','')+' @{pp}','int ix = m_s->m_16.m_size; @{vt} v; { U r; '+ini.replace('V r; ','')+' *(V4*)&v = r.q; } m_s->m_16.pushBack(v);'],pp=['@{vt} v = {r.q}; m_s->m_16.pushBack(v);','@{vt} v; *(V4*)&v = r.q; m_s->m_16.pushBack(v);'],
         C=['m_s->add(%d, %d, %d);'%(b1,b2,b3),'Sc* s = m_s; s->m_4 += %d; s->m_8 += %d; s->m_12 += %d;'%(b1,b2,b3)],pb=['m_data[m_size] = t; m_size++;','m_data[m_size++] = t;','int n = m_size; m_data[n] = t; m_size = n + 1;']),T/2,[],hk=HKV.replace('m_data[m_size] = t; m_size++;','@{pb}'))
