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
template <class T> static inline void stz(T& d, const T& v) { d = v; }
struct Rh { union { Pc* p; }; Rh() { p = 0; } Rh(const Rh& o) { p = o.p; if (p) fn_00032e9c(p->o); } void free() { if (p) { fn_00032f00(p->o); p = 0; } } ~Rh() { free(); } Rh& operator=(const Rh& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(p->o); } return *this; } };
struct Rz { void* p; bool ok() const { return p != 0; } void cl() { *this = Rz(); } void cl2() { if (p) *this = Rz(); } Rz() { p = 0; } Rz(const Rz& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { fn_00bc3740(p); p = 0; } } ~Rz() { free(); } Rz& operator=(const Rz& o) { if (this != &o) { free(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
struct Hb { void* h; Hb() { h = 0; } Hb(void* q) { h = q; } ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
extern "C" void fn_00bc3c80(void*);

struct mem_pool { u32 a, b, c; mem_pool(int id) __asm__("fn_0002b48c"); };
struct Sv { u32 t, v; };
struct K { u32 k0, k4; }; struct Fh { K* p; char q[28]; u16 h32; };
struct MM { char p[2772]; Rh a[512]; u32 ai[513]; Rh b[64]; u32 bi[67]; Rh c[64]; char p2[7908 - 7652]; u32 k7908; u32 k7912; u32 n1, n2, n3; bool b7928; };
struct GG { int k0; char p1[8]; u32 k12; char p2[20]; void* k36; Fh* k40; int k44; char p3[8]; Rh k56; u32 k60; MM* k64; };
extern GG* g_014dc254; extern u32 g_011aff30;
extern "C" char* fn_00bc2f10(char*, const char*, u32) throw(); struct St { void set(const char* t) { fn_00bc2f10(s, t, 31); } char s[32]; St() { s[0] = 0; s[1] = 0; s[2] = 0; s[3] = 0; s[4] = 0; s[5] = 0; s[6] = 0; s[7] = 0; s[8] = 0; s[9] = 0; s[10] = 0; s[11] = 0; s[12] = 0; s[13] = 0; s[14] = 0; s[15] = 0; s[16] = 0; s[17] = 0; s[18] = 0; s[19] = 0; s[20] = 0; s[21] = 0; s[22] = 0; s[23] = 0; s[24] = 0; s[25] = 0; s[26] = 0; s[27] = 0; s[28] = 0; s[29] = 0; s[30] = 0; s[31] = 0; } };
struct H2 { u16 a, b; H2() { a = 0; b = 0; } };
extern "C" { u32 fn_000769b4(u32*, const char*, int, int, int, int); int fn_0016496c(int); void* fn_00032cc0(int, u32); R12 fn_001f2288(void*, u32); const char* fn_00041bd0(Sv*); float fn_00041b94(Sv*); int fn_00041b4c(Sv*); void* fn_00bc2f30(void*, int, u32) throw(); int fn_00bc3120(char*, const char*, ...) throw(); u8 fn_00bf38b4(Rh*) throw(); char* fn_00bc2f10(char*, const char*, u32) throw(); const char* fn_00bc34b0(const char*, const char*); void fn_00171be4(u32); void fn_00bf3bcc(void*, mem_pool, void*); }
struct XB { virtual void k(); union { Pc* k4; }; u32 k8; XB() __asm__("fn_0003305c"); ~XB(); };
struct X : XB { R12 d; St nm; union { u32 k48; }; union { u32 k52; }; union { u32 k56; }; union { float k60; }; H2 h; void* operator new(__SIZE_TYPE__ n, int hp) throw() { return fn_00032cc0(fn_0016496c(hp), n); } X() : k48(0), k52(0), k56(0), k60(0) {} virtual void k(); };
struct Rk2 : Rh { Rk2(Pc* z) { p = z; if (p) fn_00032e9c(p->o); } }; struct Rk3 : Rh { Rk3(Pc* z) { p = z; fn_00032e9c(p->o); } };
struct Rk : Rh { Rk(X* x) { p = x->k4; fn_00032e9c(p->o); } }; static inline Rh gh(X* x) { Rh t; t.p = x->k4; fn_00032e9c(t.p->o); return t; }
static inline void stp(GG* g) { if (g->k40 && g->k40->p && !(g->k40->h32 & 0x80)) fn_00171be4(g->k40->p->k4); }
static inline char* d0(const RIt& i) { return (char*)(*(u32*)i.a.p + i.k); }
template<int N> static inline char* dt(const Rf<N>& r) { return d0(r.p->e[0]); }
static inline u32 hx(const char* s) { return fn_000769b4(&g_011aff30, s, 0, -1, 0, 0); }
static inline char* dp(RBk<1>* p) { return d0(p->e[0]); } static inline char* dq(RBk<1>* p) { return p ? d0(p->e[0]) : 0; }
static inline void scp(char* d, const char* s) { fn_00bc2f10(d, s, 31); }
static inline void as12(R12& d, const R12& s) { d = s; }
struct KE { char p[40]; u32 k40, k44; };
struct Bf { char s[128]; Bf() { fn_00bc2f30(s, 0, 128); } };
static inline u32 mh(const char* s, u32 k) { char buf[128]; fn_00bc2f30(buf, 0, 128); fn_00bc3120(buf, "%s%x", s, k); return hx(buf); }
static inline u32 mi(char* buf, const char* s, u32 k) { fn_00bc2f30(buf, 0, 128); fn_00bc3120(buf, "%s%x", s, k); return hx(buf); }
static inline void pf(char* buf, const char* s, u32 k) { fn_00bc3120(buf, "%s%x", s, k); }
static inline int lp(Sv*& a) { if (a->t == 1) return fn_00041b4c(a++); return (int)fn_00bc34b0(fn_00041bd0(a++), "LOOP"); }
static inline const char* lq(Sv*& a) { if (a->t == 1) return (const char*)fn_00041b4c(a++); return fn_00bc34b0(fn_00041bd0(a++), "LOOP"); }
static inline void sf(X* x, bool on) { if (on) x->k56 |= 1; else x->k56 &= ~1; }
static inline void sg(X* x, int on) { if (on) x->k56 |= 1; else x->k56 &= ~1; }
static inline void* ms(void* p, u32 n) { return fn_00bc2f30(p, 0, n); }
static inline u32 hy(const char* s, int z = 0) { return fn_000769b4(&g_011aff30, s, 0, -1, 0, 0); }
struct MM2 { char p[6868]; R12 r; };
static inline u32 pf2(char* buf, const char* s, u32 k) { fn_00bc2f30(buf, 0, 128); fn_00bc3120(buf, "%s%x", s, k); return hx(buf); }
struct B8 { union { char s[128]; u64 al_; }; B8() { fn_00bc2f30(s, 0, 128); } };
struct B9 { char s[128]; B9() { fn_00bc2f30(s, 0, 128); } } __attribute__((aligned(8)));
struct Rt : Rh { Rt(X* x) { p = x->k4; fn_00032e9c(p->o); } Rt(Pc* z, int) { p = z; fn_00032e9c(p->o); } };
static inline Rh g1(X* x) { return Rt(x); }
static inline void sq(Rh& q, const Rh& t) { q = t; }
static inline void s2(Rh& q, X* x) { s2(q, x); }
static inline bool lb(Sv*& a) { if (a->t == 1) return fn_00041b4c(a++) != 0; return fn_00bc34b0(fn_00041bd0(a++), "LOOP") != 0; }
static inline int li2(Sv*& a) { if (a->t != 1) return (int)fn_00bc34b0(fn_00041bd0(a++), "LOOP"); return fn_00041b4c(a++); }
static inline int li3(Sv*& a) { return a->t == 1 ? fn_00041b4c(a++) : (int)fn_00bc34b0(fn_00041bd0(a++), "LOOP"); }
static inline int li4(Sv*& a) { int r; if (a->t == 1) r = fn_00041b4c(a++); else r = (int)fn_00bc34b0(fn_00041bd0(a++), "LOOP"); return r; }
static inline bool li5(Sv*& a) { if (a->t == 1) return fn_00041b4c(a++); else return fn_00bc34b0(fn_00041bd0(a++), "LOOP") ? true : false; }
static inline void set1(X* x, bool on) { if (!on) x->k56 &= ~1; else x->k56 |= 1; }
static inline void st6(float& d, const float& v) { d = v; }
static inline void st7(float* d, float v) { *d = v; }
static inline void sha(X* x, char* e) { x->h.a = *(u32*)(e + 40); x->h.b = *(u32*)(e + 44); }
static inline void shb(H2& h, const KE& e) { h.a = e.k40; h.b = e.k44; }
extern "C" int fn_001f13f0(Sv* a, int n) {
  GG* g = g_014dc254; MM* m = g->k64;
  R12 r = fn_001f2288(g->k36, m->k7908);
  const char* s = fn_00041bd0(a++); float f = fn_00041b94(a++);
  char buf[128]; fn_00bc2f30(buf, 0, 128); fn_00bc3120(buf, "%s%x", s, m->k7908); hx(buf);
  Rh q;
  if (fn_00bf38b4(&q)) {
    X* x = new (g->k44) X;
    if (x) {
    { Rh t; t.p = x->k4; fn_00032e9c(t.p->o); q = t; }
    R12* z = (R12*)((char*)m + 7392); fn_00bc2f10((char*)&x->nm, s, 31); x->d = *z;
    u32 h = hx(s); x->k48 = h; *(float*)((char*)x + 60) = f; x->k52 = m->k7908; { KE* e = (KE*)dp(x->d.p); x->h.a = e->k40; x->h.b = e->k44; } x->k56 |= 1;
    if (n > 2) {
      if (!lq(a)) x->k56 &= ~1; else x->k56 |= 1;
    }
      if (n > 4) { float f1 = fn_00041b94(a++); float f2 = fn_00041b94(a); x->h.a = (int)f1; x->h.b = (int)f2; }
    } else { g->k0 = 13; if (g->k40 && g->k40->p) { if (!(g->k40->h32 & 0x80)) fn_00171be4(g->k40->p->k4); fn_00bf3bcc(m, mem_pool(11), m); g->k64 = 0; return 0; } }
  }
  m->c[m->n3] = q; m->n3++;
  return 0;
}
