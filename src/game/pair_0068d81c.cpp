#include "wkc2.h"
#include "wkc2_ref.h"
struct RBs { ~RBs() {} };
struct RAr { void* p; ~RAr() { if (p) { fn_00bc3750(p); p = 0; } } };
struct RIt { int k; RAr a; };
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
    Rf() { p = 0; }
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
struct OV { virtual void v0(); virtual void del(); Rn n; void add() { n.add(); } };
struct ROV { OV* p; ROV() : p(0) {} void rel() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ~ROV() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ROV& operator=(const ROV& o) { if (this != &o) { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } p = o.p; if (p) p->n.add(); } return *this; } };
extern "C" { void fn_00032f00(void*); void fn_00bc3740(void*); }
struct Pc { void* o; }; struct Rch { Pc* p; ~Rch() { if (p) { fn_00032f00(p->o); p = 0; } } };
struct Ha { void* h; Ha() : h(0) {} ~Ha() { if (h) { fn_00bc3740(h); h = 0; } } };
struct T4 { u32 z; ROV a, b; R20 c; ~T4() {} };
extern "C" void fn_00032e9c(void*);
struct Rh { Pc* p; Rh() { p = 0; } Rh(const Rh& o) { p = o.p; if (p) fn_00032e9c(p->o); } void free() { if (p) { fn_00032f00(p->o); p = 0; } } ~Rh() { free(); } Rh& operator=(const Rh& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(p->o); } return *this; } };
struct Rz { void* p; bool ok() const { return p != 0; } void cl() { *this = Rz(); } void cl2() { if (p) *this = Rz(); } Rz() { p = 0; } Rz(const Rz& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { fn_00bc3740(p); p = 0; } } ~Rz() { free(); } Rz& operator=(const Rz& o) { if (this != &o) { free(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
struct Hb { void* h; Hb() { h = 0; } Hb(void* q) { h = q; } ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
extern "C" void fn_00bc3c80(void*);
struct O8 { virtual ~O8(); virtual void v2(); virtual void get(const char*, R20&, u16*); Rn n; };
struct Vp { O8* p; Vp(O8* q) { p = q; if (p) p->n.add(); } ~Vp() { if (p->n.dec() == 0) delete p; } };
struct Sb { char p0[8]; float f8; char p2[8]; float f20, f24, f28, f32, f36, f40, f44, f48; char p1[80]; float k132; bool b136, b137, b138, b139, b140, b141; char r[10]; Rz k152; char r2[4]; int k160, k164, k168, k172; };
struct Y { char q[88]; O8* k88; char r[2212]; vector float v2304; u32 k2320; }; struct W8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual Rz v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20(); }; static inline void sz_(Sb* o, Rz t) { o->k172 = 0; o->k152 = t; } struct T { char p[272]; W8* k272; char q0[4]; Y* k280; s16 h284, h286; char q[4]; s16 a, b; char r[76]; float k372, k376; char r2[8]; Sb o; char r3[84]; u32 fl; char r4[20]; vector float k672; char r5[52]; float k740; char r6[1036]; float k1780, k1784, k1788; char r7[16]; vector float v1808; char r8[112]; float k1936; float k1() { return (fl & 16) ? 1.0f : k372; } float k2() { return (fl & 16) ? 1.0f : k376; } bool on() { return (fl & 16) != 0; } };

extern "C" { void fn_000cd454(Sb*, R20, u32, u32); void fn_000cd1f8(Sb*, float); void fn_000cd1e0(Sb*, float); void fn_000cd1c8(Sb*, float); void fn_000cd1b0(Sb*, float); void fn_000cd07c(Sb*, float, float, float, float); void fn_000cd0d4(Sb*, s16, s16, s16, s16); void fn_000ce80c(Sb*); void fn_000cd308(Sb*, R20, u32, int); void fn_000cd2b0(Sb*, int, const float*); int fn_00bc3770(char*); int fn_00bc3780(char*); float fn_00bc36f0(float, int); void fn_000cd234(Sb*, float*); void fn_000cd274(Sb*, float*); char* fn_00bc3760(char*, u32); int fn_00bc3120(char*, const char*, ...) throw(); struct Gs { int a, b, w, h; }; extern Gs g_014a51e4; }
static inline char* d0(const RIt& i) { return (char*)(*(u32*)i.a.p + i.k); } template<int N> static inline char* dt(const Rf<N>& r) { return r.p ? d0(r.p->e[0]) : 0; }
static inline void nn_(O8* p, const char* n, u16* i) { char s[64]; R20 b; *i = 0; fn_00bc3120(s, "%s_plt", n); p->get(s, b, i); }
extern "C" void fn_00bc3c80(void*);
static inline bool bw_(bool x) { return x; } char ck_[__builtin_offsetof(T, fl) == 648 && __builtin_offsetof(T, k740) == 740 && __builtin_offsetof(T, k1780) == 1780 && __builtin_offsetof(T, v1808) == 1808 && __builtin_offsetof(Y, k2320) == 2320 ? 1 : -1];
struct V4 { union { vector float v; float f[4]; }; }; struct Ve { vector float v; };
struct Sq : Sb { void pos(float x, float y, float z) { fn_000cd1f8(this, x); fn_000cd1e0(this, y); f8 = z; } char tl[32]; Sq() __asm__("fn_000cf47c"); ~Sq() __asm__("fn_000cda8c");
 void uv(float x, float y, float w, float h, float cw, float ch) { float u0 = x / cw, u1 = (x + w) / cw, v0 = y / ch, v1 = (y + h) / ch; f20 = u0; f24 = u0; f28 = u1; f32 = u1; f36 = v0; f44 = v0; f40 = v1; f48 = v1; } };
struct G9 { char q[112]; void* k112; }; extern G9* g_014a54b8; struct A9 { char q[3520]; s16 w, h; }; struct G8 { char q[40]; A9* k40; }; extern G8* g_014fae3c; struct S { char q[24]; float x, y, z; char r[32]; float k68; char r2[16]; float k88; };
extern "C" { u8 fn_00064f7c(void*, const char*, R20&, u32&); void fn_000cd5a0(Sb*); }
extern "C" void fn_0068d81c(S* s) { void* w = g_014a54b8->k112; A9* q = g_014fae3c->k40; if (!w || !q) return; Sq sp; fn_000cd5a0(&sp); R20 a; u32 ia = 0, ib = 0; if (!fn_00064f7c(w, "bt_f02", a, ia)) return; char* c = fn_00bc3760(d0(a.p->e[0]), ia); if (!fn_00064f7c(w, "bt_f02_plt", a, ib)) return;
float fh = q->h, fw = q->w; fn_000cd1c8(&sp, fw); fn_000cd1b0(&sp, fh); s16 w0 = q->w; sp.b138 = 1; sp.b139 = 1; sp.b140 = 1; sp.k160 = 0x1111f; fn_000cd454(&sp, a, ia, ib); sp.k168 = 1; float cw = (u32)fn_00bc3770(c), ch = (u32)fn_00bc3780(c); float hw = w0 * 0.5f; sp.pos(s->x - hw, s->y - s->k68 + q->h * -0.5f, s->z); sp.uv(0.0f, 130.0f, q->w, q->h, cw, ch); fn_000cd07c(&sp, 1.0f, 1.0f, 1.0f, s->k88); fn_000ce80c(&sp); }