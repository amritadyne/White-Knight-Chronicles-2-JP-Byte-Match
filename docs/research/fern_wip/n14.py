from hj import *
from hk1 import HKV,O1
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
def both(s,a): return [(s.replace('C1E','C2E').replace('D1E','D2E'),a)]
VEC='''struct hkV; static inline V4 ld(const hkV& a); static inline V4 sp(float f) { union { V4 q; float r[4]; } t; t.r[0] = f; return vec_splat(t.q, 0); }
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void setAll(float f) { @{sa} } void sub(const hkV& a, const hkV& b) { q = vec_sub(@{AB}); } void add(const hkV& a, const hkV& b) { q = vec_add(@{AB}); } void set(float a, float b, float c, float d = 0) { @{se} }
 void mul(const hkV& a, const hkV& b) { const V4 z = {0,0,0,0}; q = vec_madd(@{AB}, z); } void mulf(float f) { hkV t; t.setAll(f); mul(*this, t); } void mulf2(float f, const hkV& a) { hkV t; t.setAll(f); mul(t, a); } void mulf3(float f) { hkV t; t.setAll(f); mul(t, *this); } };
static inline V4 ld(const hkV& a) { return vec_ld(0, (const float*)&a); }
'''
VO=dict(AB=['a.q, b.q','ld(a), ld(b)','b.q, a.q'][:2],sa=['union { V4 q; float r[4]; } t; t.r[0] = f; q = vec_splat(t.q, 0);','V4 t; *(float*)&t = f; q = vec_splat(t, 0);','q = sp(f);'],se=['union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q;'])
if '1' in W: # world object
    go('00e1feac','._ZN2WOC1EPK18hkReferencedObjecti','''static inline int bo(const void* b, const void* p) { return @{bo}; }
struct BP { @{t0} m_id; s8 m_t, m_o; s8 m_q; void so(const void* p) { m_o = (s8)bo(this, p); } }; 
struct TB : BP { @{t0} m_cf; TB(@{ta}) @{c1} }; struct Pr { void* a; int n; int c; Pr() : a(0), n(0), c(0x80000000) {} };
struct CB { const void* m_s; u32 m_k; const void* m_m; const CB* m_p; CB(const void* s, const void* m) @{c0} };
struct Bv { u32 z[4]; void* a; u32 y[6]; Bv() __asm__("fn_01056ce4"); };
struct Co : CB { s8 m_off; u8 m_fl; u16 m_18; TB m_b; Bv m_bv; float m_ap; Co(const void* s, const void* m, int t) : CB(s, m), @{mo}m_b(t) @{c2} void own(const void* p) { @{ow} } };
struct LC : Co { hkArray<int> m_cl; LC(const void* s, const void* m, int t) : Co(s, m, t) {} };
struct Mt { u32 m_i; u16 m_c; @{mc} }; struct Nm { const char* p; Nm() : p(0) {} };
struct WO : hkReferencedObject { void* m_8; u32 m_12; LC m_c; Mt m_mt; @{nm} hkArray<int> m_120; void* m_132; WO(const hkReferencedObject* s, int t); virtual void w0(); };
WO::WO(const hkReferencedObject* s, int t) : m_8(0), m_12(0), m_c(s, 0, t)@{I} { @{B} }''',dict(O1,mo=['m_off(0), '],bo=['(int)(long)((const char*)p - (const char*)b)','int(long(p)) - int(long(b))'],t0=['u32','int'],ta=['int t'],c1=[': m_cf(0) { m_t = t; m_o = 127; m_id = 0; m_q = -1; }','{ m_o = 127; m_q = -1; m_t = t; m_id = 0; m_cf = 0; }','{ m_q = -1; m_o = 127; m_t = t; m_id = 0; m_cf = 0; }','{ m_id = 0; m_t = t; m_o = 127; m_q = -1; m_cf = 0; }'],c0=[': m_s(s), m_k(0xffffffff), m_m(m), m_p(0) {}','{ m_s = s; m_m = m; m_p = 0; m_k = 0xffffffff; }'],
      c2=['{ @{X} }'],X=Perm(['m_ap = -1.0f;','m_fl = 0;','m_18 = 0;','m_b.so(this);']),ow=['m_off = (s8)bo(this, p);'],mc=['Mt() : m_i((u32)-47), m_c(0) {}','Mt() { m_i = (u32)-47; m_c = 0; }'],nm=['void* m_116;'],I=[', m_116(0), m_132(0)','',', m_116(0)'],B=['m_c.own(this); if (s) s->addReference(); @{b1}','if (s) s->addReference(); @{b1}'],b1=['m_132 = 0;','']),T,both('._ZN2WOC1EPK18hkReferencedObjecti','00e20118'),hk=HKV)
if '2' in W: # convex vertices shape
    go('00d8e1e4','._ZN2CSC1EPfiPviRKS_f',VEC+'''struct Sh : hkReferencedObject { u32 m_8; int m_12; Sh(int t) : m_8(0), m_12(t) {} virtual void s0(); }; struct Cx : Sh { float m_16; Cx(int t, float r) : Sh(t), m_16(r) {} virtual void s1(); };
struct Ab { hkV m_min, m_max; void he(hkV& o) const { @{hs} } void ce(hkV& o) const { @{h2} } };
struct FV { V4 a, b, c; }; template <class X> struct Ax { X* d; int n; int c; Ax(X* p, int s) @{ax} };
struct CS : Cx { hkV m_h; hkV m_c; Ax<FV> m_r; int m_nv; Ax<V4> m_p; void* m_92; CS(FV* rv, int nv, V4* pl, int np, const Ab& ab, float r); virtual void s2(); };
CS::CS(FV* rv, int nv, V4* pl, int np, const Ab& ab, float r) : Cx(6, r), m_r(rv, @{dv}), m_nv(nv), m_p(pl, np), m_92(0) { ab.he(m_h); ab.ce(m_c); @{B} }''',dict(O1,**VO,hs=['o.sub(m_max, m_min); @{h1}','hkV t; t.sub(m_max, m_min); t.mulf(0.5f); o = t;','hkV h; h.setAll(0.5f); o.sub(m_max, m_min); o.mul(o, h);','hkV h; h.setAll(0.5f); hkV t; t.sub(m_max, m_min); o.mul(t, h);'],ax=[': d(p), n(s), c(s | 0x80000000) {}',': d(p), n(s), c(0x80000000 | s) {}'],dv=['(nv + 3) / 4','((nv + 3) & ~3) / 4'],h1=['o.mulf(0.5f);','o.mulf3(0.5f);'],h2=['o.add(m_max, m_min); o.mulf(0.5f);','o.add(m_min, m_max); o.mulf(0.5f);','o.add(m_max, m_min); o.mulf3(0.5f);'],B=['']),T,both('._ZN2CSC1EP2FViPDv4_fiRK2Abf','00d8e31c'),hk=HKV) if 0 else None
    B=VEC+'''struct Sh : hkReferencedObject { u32 m_8; int m_12; Sh(int t) : m_8(0), m_12(t) {} virtual void s0(); }; struct Cx : Sh { float m_16; Cx(int t, float r) : Sh(t), m_16(r) {} virtual void s1(); };
struct Ab { hkV m_min, m_max; void he(hkV& o) const { @{hs} } void ce(hkV& o) const { @{h2} } };
struct FV { V4 a, b, c; }; template <class X> struct Ax { X* d; int n; int c; Ax(X* p, int s) @{ax} };
struct CS : Cx { hkV m_h; hkV m_c; Ax<FV> m_r; int m_nv; Ax<hkV> m_p; void* m_92; CS(FV* rv, int nv, hkV* pl, int np, const Ab& ab, float r); virtual void s2(); };
CS::CS(FV* rv, int nv, hkV* pl, int np, const Ab& ab, float r) : Cx(6, r), m_r(rv, @{dv}), m_nv(nv), m_p(pl, np), m_92(0) { ab.he(m_h); ab.ce(m_c); }'''
    go('00d8e1e4','._ZN2CSC1EP2FViP3hkViRK2Abf',B,dict(O1,**VO,hs=['o.sub(m_max, m_min); @{h1}','hkV t; t.sub(m_max, m_min); t.mulf(0.5f); o = t;','hkV h; h.setAll(0.5f); o.sub(m_max, m_min); o.mul(o, h);','hkV h; h.setAll(0.5f); hkV t; t.sub(m_max, m_min); o.mul(t, h);'],ax=[': d(p), n(s), c(s | 0x80000000) {}',': d(p), n(s), c(0x80000000 | s) {}'],dv=['(nv + 3) / 4','((nv + 3) & ~3) / 4'],h1=['o.mulf(0.5f);','o.mulf3(0.5f);'],h2=['o.add(m_max, m_min); o.mulf(0.5f);','o.add(m_min, m_max); o.mulf(0.5f);','o.add(m_max, m_min); o.mulf3(0.5f);']),T,both('._ZN2CSC1EP2FViP3hkViRK2Abf','00d8e31c'),hk=HKV)
if '3' in W: # animation control
    go('00f763dc','._ZN2DCC1EfPv8hkFlagsBi',VEC+'''struct Ba : hkReferencedObject { u32 z[8]; Ba(@{bt}) __asm__("fn_00f9a088"); }; ''',dict(O1,**VO,bt=['']),T,[],hk=HKV) if 0 else None
if '4' in W:
    go('00f6c15c','._ZN2RUC1ERK2Cn',VEC+'''extern const hkV g_01557280; struct Cn { hkV a, b, c, m_48; }; struct Lk { u32 z[32]; Lk() __asm__("fn_00b90ec8"); }; extern "C" void fn_00b90ec8(void* p, u8* c, int n);
struct RU : hkReferencedObject { u8 m_16[128] __attribute__((aligned(16))); void* m_144; void* m_148; hkV m_160; void* m_176; hkBool m_180; hkV m_192, m_208, m_224; RU(const Cn& c); virtual void r0(); };
RU::RU(const Cn& c) { @{P} }''',dict(O1,**VO,P=['']),T,[],hk=HKV) if 0 else None
