from hj import *
from hk1 import HKV,O1
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
def both(s,a): return [(s.replace('C1E','C2E').replace('D1E','D2E'),a)]
if '1' in W:
    o=dict(O1,b8=['m_180 = false;','m_180 = hkBool(false);','m_180.m_bool = 0;','m_180.m_bool = false;','hkBool b(false); m_180 = b;','m_180.st(false);','{ s8 b = 0; m_180.m_bool = b; }'],cg=['','const'],zz=['q = g_01557280.q;','*this = g_01557280;','const hkV& s = g_01557280; q = s.q;'],mc=['fn_00b90ec8(m_16, &c, 117);','m_16.cp(c);','m_16 = *(const Bl*)&c;'],bl=['struct Bl { u8 b[117]; void cp(const Cn& c) { fn_00b90ec8(this, &c, 117); } };'],al=['',' __attribute__((aligned(16)))'],mt=['Bl m_16'],P=Perm(['m_144 = 0;','m_148 = 0;','m_160 = c.m_48;','m_176 = 0;','@{b8}','m_192.z();','m_208.z();','m_224.z();']))
    go('00f6c15c','._ZN2RUC1ERK2Cn','''struct hkV { V4 q; void z(); }; extern @{cg} hkV g_01557280; inline void hkV::z() { @{zz} }
struct Cn { hkV a, b, c, m_48; }; extern "C" void fn_00b90ec8(void* p, const void* c, int n);
@{bl}
struct RU : hkReferencedObject { @{mt}@{al}; u8 pd[11]; void* m_144; void* m_148; hkV m_160; void* m_176; hkBool m_180; hkV m_192, m_208, m_224; RU(const Cn& c); virtual void r0(); };
RU::RU(const Cn& c) { @{mc} @{P} }''',o,T,both('._ZN2RUC1ERK2Cn','00f6c228'),hk=HKV)
if '2' in W: # multi ray
    go('00de6998','._ZN2MRC1EPK2Ryif','''extern const V4 g_0120e1d0, g_0120e230;
struct hkV { V4 q; void sub(const hkV& a, const hkV& b) { q = vec_sub(a.q, b.q); } float& w() { return ((float*)&q)[3]; }
 static inline V4 dot(V4 a) { const V4 z = {0,0,0,0}; V4 p = vec_madd(a, a, z); @{dt} }
 static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(@{ce}); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, @{hf}, z); V4 e = vec_madd(vec_nmsub(@{ns}, @{one}), h, r); return vec_sel(e, z, m); }
 float nl() { const V4 z = {0,0,0,0}; V4 l = dot(q); V4 i = isq(l); @{len} q = vec_madd(q, vec_splat(i, 0), z); @{rt} }
 void am(float f, const hkV& a) { const V4 z = {0,0,0,0}; union { V4 q; float r[4]; } t; t.r[0] = f; @{am} } };
struct Ry { hkV m_s, m_e; }; template <class X> struct AX : hkArray<X> { X* expandBy(int n) { int o = this->m_size; int s = @{es}; if (s > (this->m_capacityAndFlags & 0x3fffffff)) { @{rs} } this->m_size = s; return this->m_data + o; } };
extern "C" void fn_00c86700(void* a, int n, int e);
struct Sh : hkReferencedObject { u32 m_8; int m_12; Sh(int t) : m_8(0), m_12(t) {} virtual void s0(); };
struct MR : Sh { AX<Ry> m_r; float m_28; MR(const Ry* r, int n, float d); virtual void m0(); };
MR::MR(const Ry* r, int n, float d) : Sh(24) { m_28 = d; Ry* o = m_r.expandBy(n); @{lp} }''',dict(O1,dt=['V4 c = vec_sld(p, p, 8); V4 b = vec_sld(p, p, 4); return vec_add(vec_add(p, c), b);','V4 b = vec_sld(p, p, 4); V4 c = vec_sld(p, p, 8); return vec_add(vec_add(p, c), b);','return vec_add(vec_add(p, vec_sld(p, p, 8)), vec_sld(p, p, 4));'],ce=['l, z','z, l'],hf=['g_0120e230','(V4){0.5f,0.5f,0.5f,0.5f}'],one=['g_0120e1d0','(V4){1.0f,1.0f,1.0f,1.0f}'],ns=['l, rr','rr, l'],
      len=['union { V4 q; float r[4]; } t; t.q = vec_madd(i, l, z);','union { V4 q; float r[4]; } t; t.q = vec_madd(l, i, z);'],rt=['return t.r[0];'],am=['q = vec_add(q, vec_madd(a.q, vec_splat(t.q, 0), z));'],
      es=['n + o','o + n'],rs=['int c = (this->m_capacityAndFlags & 0x3fffffff) * 2; fn_00c86700(this, s < c ? c : s, sizeof(X));','int c = (this->m_capacityAndFlags & 0x3fffffff) * 2; if (s >= c) c = s; fn_00c86700(this, c, sizeof(X));'],
      lp=['for (int i = n - 1; i >= 0; i--) { @{b} o++; r++; }','for (int i = 0; i < n; i++) { @{b} o++; r++; }','for (int i = 0; i < n; i++) { @{b} r++; o++; }'],
      b=['o->m_s = r->m_s; o->m_e = r->m_e; hkV v; v.sub(o->m_e, o->m_s); o->m_s.w() = v.nl(); o->m_e.am(m_28, v);','*o = *r; hkV v; v.sub(o->m_e, o->m_s); float l = v.nl(); o->m_s.w() = l; o->m_e.am(m_28, v);','o->m_s = r->m_s; o->m_e = r->m_e; hkV v; v.sub(r->m_e, r->m_s); o->m_s.w() = v.nl(); o->m_e.am(m_28, v);']),T,both('._ZN2MRC1EPK2Ryif','00de6c18'),hk=HKV)
