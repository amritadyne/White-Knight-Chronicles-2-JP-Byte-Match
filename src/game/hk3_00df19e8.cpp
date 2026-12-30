#include "wkc2.h"
extern int pad0; extern int pad1; extern int pad2; extern int pad3; extern int pad4; extern int pad5; extern int pad6; extern int pad7; 
extern int ke0; extern "C" int stub_pad_0() { return ke0; }
extern int ke1; extern "C" int stub_pad_1() { return ke1; }
extern int ke2; extern "C" int stub_pad_2() { return ke2; }
extern int ke3; extern "C" int stub_pad_3() { return ke3; }
typedef vector float V4;
struct RO { virtual ~RO() {} virtual void v2(); u16 ms, rc; RO() : rc(1) {} };
struct Sh : RO { u32 ud; int ty; };
struct L0 : Sh { virtual ~L0() {} virtual void v2(); };
struct L1 : L0 { virtual ~L1() {} virtual void v2(); };
struct L2 : L1 { virtual ~L2() {} virtual void v2(); };
struct Sp : L2 { float r; u32 pad[3]; Sp(float r) __asm__("fn_00d93058"); virtual ~Sp() {} virtual void v2(); };
struct Rt { float f[12]; };
struct Vv { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } void ze() { q = (V4)__extension__ (vector float){0,0,0,0}; } };
struct Ro { Vv a, b, c; Vv& co(int i) { return (&a)[i]; } void id() { co(0).ze(); co(1).ze(); co(2).ze(); co(0)(0) = 1.0f; co(1)(1) = 1.0f; co(2)(2) = 1.0f; } };
struct Tr { Ro r; V4 t; };
struct Bd { const Sh* s; u32 k; const void* m; const Bd* p; Bd(const Sh* s_, const void* m_) { s = s_; m = m_; p = 0; k = 0xffffffff; } };
struct hkpCollidableCollidableFilter {
    virtual ~hkpCollidableCollidableFilter() {}
    virtual void hkpCollidableCollidableFilter_0();
};
struct hkpShapeCollectionFilter {
    virtual ~hkpShapeCollectionFilter() {}
    virtual void hkpShapeCollectionFilter_0();
    virtual void hkpShapeCollectionFilter_1();
    virtual void hkpShapeCollectionFilter_2();
};
struct hkpRayShapeCollectionFilter {
    virtual ~hkpRayShapeCollectionFilter() {}
    virtual void hkpRayShapeCollectionFilter_0();
};
struct hkpRayCollidableFilter {
    virtual ~hkpRayCollidableFilter() {}
    virtual void hkpRayCollidableFilter_0();
};
struct Fl : RO, hkpCollidableCollidableFilter, hkpShapeCollectionFilter, hkpRayShapeCollectionFilter, hkpRayCollidableFilter { u32 z[2]; int kd; u32 z1[3]; Fl() __asm__("fn_00dd358c"); virtual void cf0(); virtual void cf1(); virtual void cf2(); virtual void cf3(); virtual void cf4(); virtual void cf5(); virtual void cf6(); };
struct Nf : Fl { Nf() { kd = 1; } virtual ~Nf() __asm__("fn_00dd49cc"); virtual void cf0(); };
struct Ci { u32 z[8]; float tol; u32 z1[3]; const Fl* f; u32 z2[23]; };
struct Cb { Cb() { rs(); } virtual void ad(const void*); virtual ~Cb() {} virtual void rs() { ed = 3.40282e+38f; } float ed; };
struct Cp { Vv pos, nor; void sd(float d) { nor(3) = d; } };
struct Cc : Cb { Cp cp; const void* a; u32 ka[2]; const void* b; Cc() { rs(); } virtual void rs() { a = 0; cp.sd(3.40282e+38f); Cb::rs(); } virtual void ad(const void*); const void* gt() const { return a ? b : 0; } virtual ~Cc() {} bool hh() const { return a != 0; } const void* gb() const { return b; } const void* const& ga() const { return a; } };
typedef void (*Fn)(const Bd& a, const Bd& b, const Ci& in, Cb& c);
struct F5 { Fn a, b, c, d; u32 e; };
struct Dp { u8 z[416]; u8 t0[32][32]; u8 z1[1024]; F5 fn[64]; };
struct Wd { u8 z[116]; const Ci* ci; u32 z1; const Dp* d; const void* f(const Sh* s, const V4& p) __asm__("xg"); };
extern "C" const void* g_015571c0[];
const void* Wd::f(const Sh* s, const V4& p) {
  Sp sp(0.01f); Tr t; t.t = p; t.r.id(); Bd a(&sp, &t), b(s, g_015571c0); Cc c; Fn fn = d->fn[d->t0[sp.ty][s->ty]].c; Ci in = *ci; in.tol = 1.70141e+38f; Nf nf; in.f = &nf; fn(a, b, in, c); const void* r = 0; if (c.hh()) r = c.b; return r; }
// as .xg 00df19e8
