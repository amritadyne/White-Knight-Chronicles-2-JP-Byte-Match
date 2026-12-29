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

struct mem_pool { u32 a, b, c; mem_pool(int id) __asm__("fn_0002b48c"); };
struct K { u32 k0, k4; }; struct Fh { K* p; char q[28]; u16 h32; };
struct MM { char p[2772]; Rh a[512]; u32 ai[513]; Rh b[64]; u32 bi[67]; Rh c[64]; u32 ci[66]; u32 n1, n2, n3; bool b7928; };
inline void* operator new(unsigned int, void* p) { return p; }
struct GG { int k0; char p1[8]; u32 k12; char p2[20]; void* k36; Fh* k40; int k44; char p3[8]; Rh k56; u32 k60; MM* k64; };
struct X { u32 k0; Pc* k4; char p[10]; void* operator new(__SIZE_TYPE__ n, int, u16, u16, u16) throw() __asm__("fn_00226040"); X(u32 h) __asm__("fn_00226164"); X(); u16 h18, h20, h22, h24, h26, h28, h30, h32; };
extern GG* g_014dc254; extern u32 g_011aff30;
extern "C" { u32 fn_000769b4(u32*, u32, int, int, int, int); int fn_0016496c(int); void* fn_00bc2ee0(void*, const void*, u32); void fn_001f466c(void*, u32, Rh); void fn_00171be4(u32); void fn_00bf3bcc(void*, mem_pool, void*); }
static inline void stp(GG* g) { if (g->k40 && g->k40->p && !(g->k40->h32 & 0x80)) fn_00171be4(g->k40->p->k4); }
struct Ru : Rh { Ru() {} Ru(X* x) { p = 0; p = x->k4; fn_00032e9c(p->o); } };
static inline void cpr(Rh* d, const Rh* s, const u32& n) { for (u32 i = 0; i < n; i++, d++, s++) *d = *s; } static inline void cps(const Rh* s, Rh* d, const u32& n) { for (u32 i = 0; i < n; i++, s++, d++) *d = *s; }
struct XP { X* p; XP(X* q) : p(q) {} operator X*() const { return p; } };
static inline X* mkx(int a, u16 b, u16 c, u16 d, u32 h) { return new (a, b, c, d) X(h); }
static inline X* mky(int a, u16 b, u16 c, u16 d, u32 h) { X* x = new (a, b, c, d) X(h); if (!x) return 0; return x; }
extern "C" void fn_001ef280() {
  GG* g = g_014dc254; if (!g || !g->k64) return; MM* m = g->k64;
  if (m->b7928) { m->b7928 = 0; return; }
  if (g->k0 == 1) {
    u32 h = fn_000769b4(&g_011aff30, g->k12, 0, -1, 0, 0);
    X* x = new (fn_0016496c(g->k44), m->n1, m->n2, m->n3) X(h);
    if (x) { char* y = (char*)x; Rh r; r.p = x->k4; fn_00032e9c(r.p->o); { Rh* d = (Rh*)((u32)x->h18 + (u32)y); const Rh* s = m->a; for (u32 i = 0; i < m->n1; i++, d++, s++) *d = *s; } fn_00bc2ee0((char*)y + x->h20, m->ai, m->n1 * 4); { Rh* d = (Rh*)((char*)y + x->h24); const Rh* s = m->b; for (u32 i = 0; i < m->n2; i++, d++, s++) *d = *s; } fn_00bc2ee0((char*)y + x->h26, m->bi, m->n2 * 4); { Rh* d = (Rh*)((char*)y + x->h30); const Rh* s = m->c; for (u32 i = 0; i < m->n3; i++, d++, s++) *d = *s; } fn_00bc2ee0((char*)y + x->h32, m->ci, m->n3 * 4);  fn_001f466c(g->k36, g->k12, r); g->k56 = r; } else { g->k0 = 10; stp(g); }
  } else stp(g);
  fn_00bf3bcc(m, mem_pool(11), m); g->k64 = 0;
}
