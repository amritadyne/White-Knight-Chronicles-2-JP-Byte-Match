#include "wkc2.h"
template <class T, class U> static inline void stc_(T& d, const U& v) { d = v; }
struct PA0; struct PB0;
#include "wkc2_ref.h"
struct RBs { ~RBs() {} };
struct RAr { u16* p; ~RAr() { if (p) { fn_00bc3750(p); p = 0; } } };
struct RIt { struct PB0* k; RAr a; };
static inline void rf_dec(volatile int* n) { --*n; }
static inline void rf_inc(volatile int* n) { ++*n; }
static inline int rf_get(volatile int* n) { return *n; }
template <int N> struct RBk : RBs {
    int n;
    RIt e[N];
    void operator delete(void* p) { fn_000f3500(0, p, 4 + 8 * N); }
    int release() { return --*(volatile int*)&n; }
    void addref() { rf_inc(&n); rf_get(&n); }
};
template <int N> struct Rf {
    RBk<N>* p;
    void free() { if (p) { if (p->release() == 0) delete p; p = 0; } }
    bool ok() const { return p != 0; } void cl() { *this = Rf(); } void cl2() { if (p) *this = Rf(); } bool operator==(const Rf& o) const { return p == o.p; } bool operator!=(const Rf& o) const { return p != o.p; }
    Rf() { p = 0; }
    Rf(const Rf& o) { p = 0; *this = o; }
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
struct Ha { u16* h; Ha() : h(0) {} ~Ha() { if (h) { fn_00bc3740(h); h = 0; } } };
struct T4 { union { u32 z; u8 u185295_0; }; ROV a, b; R20 c; ~T4() {} };
extern "C" void fn_00032e9c(void*);
struct Rh { Pc* p; Rh() { p = 0; } Rh(const Rh& o) { p = o.p; if (p) fn_00032e9c(p->o); } void free() { if (p) { fn_00032f00(p->o); p = 0; } } ~Rh() { free(); } Rh& operator=(const Rh& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(p->o); } return *this; } };
struct Rz { u16* p; char ok() const { return p != 0; } void cl() { *this = Rz(); } void cl2() { if (p) *this = Rz(); } Rz() { p = 0; } Rz(const Rz& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { fn_00bc3740(p); p = 0; } } ~Rz() { free(); } Rz& operator=(const Rz& o) { if (this != &o) { free(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
struct Hb { void* h; Hb() { h = 0; } Hb(void* q) { h = q; } ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
extern "C" void fn_00bc3c80(void*);

typedef vector float vf4;
struct V4 { float x, y, z, w; void s1(float a) { w = a; x = a; y = a; z = a; } void s2(float a) { x = y = z = w = a; } void s3(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } void s4(float a, float b, float c, float d) { w = d; x = a; y = b; z = c; } void s5(float a) { x = a; y = a; z = a; w = a; } };
static inline V4 mv(float a) { V4 t; t.x = a; t.y = a; t.z = a; t.w = a; return t; } static inline V4 mv4(float a, float b, float c, float d) { V4 t; t.x = a; t.y = b; t.z = c; t.w = d; return t; }
struct CC { bool p[20]; u16* k20; u16* k24; float k28, k32; void* k36; float k40; int k44; float k48; union { V4 k52[4]; float m[4][4]; float f[16]; }; s8 p1[16]; float k132; bool b136, b137, b138, b139, b140, b141; union { u8 p2[18]; char u326235_0; }; u32 k160, k164, k168, k172; R20 k176; struct PA0* k180; struct PA0* k184; struct PA0* k188; R20 k192; u32 k196, k200; };
extern "C" { void fn_00032e9c(void*); void stub_000cd0ac(CC*, float, float, float, float) __attribute__((noinline)); }
void stub_000cd0ac(CC* p0, float p1, float p2, float p3, float p4) { __asm__ volatile ("" : : "r"(p0), "f"(p1), "f"(p2), "f"(p3), "f"(p4)); fn_00032e9c(0); }
extern "C" void fn_000cd5a0(CC* c) { c->k40 = 0.99000001f; c->k20 = 0; c->k36 = 0; c->k24 = 0; c->k28 = 0.99000001f; c->k44 = 0; c->k32 = 0.99000001f; c->k48 = 0.99000001f; for (int i = 0; i < 4; i++) { for (int j = 0; j < 4; j++) c->m[i][j] = 1.0f; }
  stub_000cd0ac(c, 0.0f, 0.0f, 0.0f, 0.0f); stc_(c->k160, 69913); c->k164 = 0; c->b136 = 0; c->b141 = 0; c->b137 = 0; c->k132 = 0; stc_(c->k168, 1); c->k172 = 0; c->k176 = R20();
  c->k180 = 0; c->k184 = 0; c->b139 = 0; c->b140 = 0; c->b138 = 0; c->k188 = 0;
  c->k192 = R20();
  c->k196 = 0; c->k200 = 0;
}
