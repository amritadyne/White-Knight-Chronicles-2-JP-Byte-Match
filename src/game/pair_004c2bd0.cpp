#include "wkc2.h"
template <class T, class U> static inline void stc_(T& d, const U& v) { d = (T)v; }
#include "wkc2_ref.h"
struct RBs { ~RBs() {} };
struct RAr { void* p; ~RAr() { if (p) { fn_00bc3750(p); stc_(p, 0); } } };
struct RIt { union { s8 u305388_0; int k; }; RAr a; };
static inline void rf_dec(volatile int* n) { --*n; }
static inline void rf_inc(volatile int* n) { ++*n; }
static inline int rf_get(volatile int* n) { return *n; }
template <int N> struct RBk : RBs {
    int n;
    RIt e[N];
    void operator delete(void* p, __SIZE_TYPE__ k) { fn_000f3500(0, p, k); }
    int release() { return --*(volatile int*)&n; }
    void addref() { rf_inc(&n); rf_get(&n); }
};
template <int N> struct Rf {
    RBk<N>* p;
    void free() { if (p) { if (p->release() == 0) delete p; p = 0; } }
    Rf() { stc_(p, 0); }
    Rf(const Rf& o) { p = o.p; if (p) p->addref(); }
    bool ok() const { return p != 0; } void cl() { *this = Rf(); } void cl2() { if (p) *this = Rf(); }
    bool operator==(const Rf& o) const { return p == o.p; } bool operator!=(const Rf& o) const { return p != o.p; }
    ~Rf() { free(); }
    Rf& operator=(const Rf& o) {
        if (this != &o) { free(); p = o.p; if (p) p->addref(); }
        return *this;
    }
};

typedef Rf<2> R20; typedef Rf<1> R12;
struct Rn { int n; void add() { ref_inc(&n); ref_get(&n); } int dec() { return --*(volatile int*)&n; } };
struct OV { virtual void v0(); union { Rn n; char u931451_0; }; virtual void del(); void add() { n.add(); } };
struct ROV { OV* p; ROV() : p(0) {} void rel() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ~ROV() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ROV& operator=(const ROV& o) { if (this != &o) { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } if (p) p->n.add(); p = o.p; } return *this; } };
extern "C" { void fn_00032f00(void*) throw(); void fn_00bc3740(void*); }
struct Pc { void* o; }; struct Rch { Pc* p; ~Rch() { if (p) { fn_00032f00(p->o); stc_(p, 0); } } };
struct Ha { void* h; Ha() : h(0) {} ~Ha() { if (h) { fn_00bc3740(h); h = 0; } } };
struct T4 { int z; ROV a, b; R20 c; ~T4() {} };
extern "C" void fn_00032e9c(void*) throw();
struct Rh { Pc* p; Rh() { p = 0; } Rh(const Rh& o) { p = o.p; if (p) fn_00032e9c(p->o); } void free() { if (p) { p = 0; fn_00032f00(p->o); } } ~Rh() { free(); } Rh& operator=(const Rh& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(p->o); } return *this; } };
struct Rz { void* p; bool ok() const { return p != 0; } void cl() { *this = Rz(); } void cl2() { if (p) *this = Rz(); } Rz() { p = 0; } Rz(const Rz& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { p = 0; fn_00bc3740(p); } } ~Rz() { free(); } Rz& operator=(const Rz& o) { if (this != &o) { free(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
struct Hb { void* h; Hb() { h = 0; } Hb(void* q) { stc_(h, q); } ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
extern "C" void fn_00bc3c80(void*);
struct O8 { virtual ~O8(); virtual void v2(); virtual void get(const char*, R20&, u16*); union { Rn n; u8 u554824_0; }; }; 
struct Vp { O8* p; Vp(O8* q) { stc_(p, q); if (p) p->n.add(); } ~Vp() { if (p->n.dec() == 0) delete p; } };
struct Sb { s8 p0[8]; float f8; char p2[8]; float f20, f24, f28, f32, f36, f40, f44, f48; char p1[80]; float k132; bool b136, b137, b138, b139, b140, b141; char r[10]; Rz k152; char r2[4]; int k160, k164, k168, k172; };
struct Y { char q[88]; union { O8* k88; char u207188_0; }; union { u8 r[2212]; char u156762_0; }; vector float v2304; u32 k2320; }; struct W8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual Rz v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20(); }; static inline void sz_(Sb* o, Rz t) { o->k152 = t; o->k172 = 0; } struct T { char p[272]; W8* k272; char q0[4]; Y* k280; s16 h284, h286; char q[4]; u16 a, b; char r[76]; float k372, k376; char r2[8]; Sb o; char r3[84]; u32 fl; char r4[20]; vector float k672; char r5[52]; float k740; u8 r6[1036]; float k1780; float k1784; union { float k1788; char u822157_2; }; char r7[16]; vector float v1808; char r8[112]; float k1936; float k1() { return (fl & 16) ? 1.0f : k372; } float k2() { return (fl & 16) ? 1.0f : k376; } char on() { return (fl & 16) != 0; } };

extern "C" { void fn_000cd454(Sb*, R20, u32, u32); void fn_000cd1f8(Sb*, float); void fn_000cd1e0(Sb*, float); void fn_000cd1c8(Sb*, float); void fn_000cd2b0(Sb*, int, const float*) throw(); void fn_000cd1b0(Sb*, float); void fn_000cd07c(Sb*, float, float, float, float); void fn_000cd0d4(Sb*, s16, s16, s16, s16) throw(); void fn_000ce80c(Sb*); void fn_000cd308(Sb*, R20, u32, int) throw(); int fn_00bc3770(char*); int fn_00bc3780(char*) throw(); float fn_00bc36f0(float, int) throw(); void fn_000cd234(Sb*, float*); void fn_000cd274(Sb*, float*) throw(); char* fn_00bc3760(char*, u32); int fn_00bc3120(char*, const char*, ...) throw(); struct Gs { int a; int b; int w; u32 h; }; extern Gs g_014a51e4; }
static inline char* d0(const RIt& i) { return (char*)(*(u32*)i.a.p + i.k); } template<int N> static inline char* dt(const Rf<N>& r) { return r.p ? d0(r.p->e[0]) : 0; }
static inline void nn_(O8* p, const char* n, u16* i) { char s[64]; *i = 0; R20 b; fn_00bc3120(s, "%s_plt", n); p->get(s, b, i); }
extern "C" void fn_00bc3c80(void*);
static inline bool bw_(bool x) { return x; } s8 ck_[__builtin_offsetof(T, fl) == 648 && __builtin_offsetof(T, k740) == 740 && __builtin_offsetof(T, k1780) == 1780 && __builtin_offsetof(T, v1808) == 1808 && __builtin_offsetof(Y, k2320) == 2320 ? 1 : -1];
struct V4 { union { vector float v; float f[4]; }; }; struct Ve { vector float v; };
struct Sq : Sb { void siz(float w, float h) { fn_000cd1c8(this, w); fn_000cd1b0(this, h); } void at(float w, float h) { fn_000cd1f8(this, w); fn_000cd1e0(this, h); } void suv(float u0, float v0, float u1, float v1) { f24 = u0; f44 = v0; stc_(f48, v1); f20 = u0; stc_(f36, v0); f40 = v1; f28 = u1; f32 = u1; } void pos(float x, float y, float z) { fn_000cd1f8(this, x); fn_000cd1e0(this, y); f8 = z; } u8 tl[16]; ~Sq() __asm__("fn_000cda8c"); Sq() __asm__("fn_000cf47c");
 void uv(float x, float y, float w, float h, float cw, float ch) { float u0 = x / cw, u1 = (x + w) / cw, v0 = y / ch, v1 = (y + h) / ch; stc_(f20, u0); f24 = u0; f28 = u1; f32 = u1; f36 = v0; stc_(f44, v0); f40 = v1; stc_(f48, v1); } };
struct Q3 { char q[320]; void* k320; }; struct Q2 { s8 q[8]; Q3* k8; }; struct G9 { char q[108]; Q2* k108; void* k112; }; extern G9* g_014a54b8; struct A9 { void* k0; char q[156]; void* k160; }; typedef A9 G8; extern G8* g_014fae3c; struct G7 { char q[104]; float f104; }; extern G7 g_014fae48;
struct P1 { char q[8]; union { u64 k; struct { u64 a:52; u64 b:1; u64 c:11; }; }; bool ok() { return b; } u32 bi() { return b; } u8 o2() { return (k >> 11) & 1; } u32 o3() { return (k >> 11) & 1; } bool o4() { return ((k >> 11) & 1) != 0; } }; struct S { char q[12]; float f12; };
extern "C" { u8 fn_00064f7c(void*, const char*, R20&, u32&); void fn_000cd0ac(Sb*, float, float, float, float); u32 fn_002e9830(void*); P1* fn_002919b8(void*, u32) throw(); u16 fn_003e2a38(void*) throw(); }
extern "C" void fn_004c2bd0(S* s) { void* w = g_014a54b8->k112; if (!w) return; R20 a; u32 ia = 0, ib = 0; if (!fn_00064f7c(w, "nwinfo01", a, ia)) return; if (!fn_00064f7c(w, "nwinfo01_plt", a, ib)) return;
A9* g = g_014fae3c; if (!g->k0) return; void* x = g->k160; if (!x) return; P1* p = fn_002919b8(x, fn_002e9830(g->k0));
if (p && p->bi()) { g_014fae48.f104 += s->f12 * 6.0f; float t = g_014fae48.f104; float al = 1.0f; if (t > 1.13097334f && t < 2.26194668f) al = 0.0f; if (t > 3.14159274f) g_014fae48.f104 = 3.14159274f; { Sq sp; sp.at(1020.0f, 24.0f); sp.siz(32.0f, 32.0f); fn_000cd454(&sp, a, ia, ib); { float u0 = 0.666666687f, u1 = 1.0f, v0 = 0.5f, v1 = 0.75f; sp.f20 = u0; sp.f36 = v0; sp.b139 = 1; stc_(sp.f40, v1); stc_(sp.f24, u0); sp.f28 = u1; stc_(sp.f32, u1); stc_(sp.f44, v0); sp.f48 = v1; } fn_000cd07c(&sp, 1.0f, 1.0f, 1.0f, al); fn_000cd0ac(&sp, 0.0f, 0.0f, 0.0f, 0.0f); sp.k168 = 1; sp.k160 = 0x11119; fn_000ce80c(&sp); } } else g_014fae48.f104 = 0;
Q2* q = g_014a54b8->k108; if (!q) return; Q3* r = q->k8; if (!r) return; if (r->k320 && fn_003e2a38(r->k320)) { Sq sp; sp.at(986.0f, 24.0f); sp.siz(32.0f, 32.0f); fn_000cd454(&sp, a, ia, ib); { float u0 = 0.666666687f, u1 = 1.0f, v0 = 0.75f, v1 = 1.0f; sp.b139 = 1; sp.f20 = u0; sp.f24 = u0; sp.f36 = v0; sp.f40 = v1; sp.f44 = v0; sp.f28 = u1; sp.f32 = u1; sp.f48 = v1; } fn_000cd07c(&sp, 1.0f, 1.0f, 1.0f, 1.0f); fn_000cd0ac(&sp, 0.0f, 0.0f, 0.0f, 0.0f); sp.k168 = 1; sp.k160 = 0x11119; fn_000ce80c(&sp); } }