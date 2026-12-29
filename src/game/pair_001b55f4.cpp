#include "wkc2.h"
extern "C" { void fn_00bc3750(void*); void fn_000f3500(int, void*, unsigned int); void* fn_00bc2ee0(void*, const void*, unsigned int); }
struct Hb { void* h; Hb() : h(0) {} ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
struct Rc0 { volatile int n; ~Rc0() {} void add() { ++n; (void)n; } int dec() { --n; return n; } };
struct Se { u32 a; Hb h; };
struct C20 : Rc0 { Se e[2]; void operator delete(void* p, unsigned int n) { fn_000f3500(0, p, n); } };
struct C12 : Rc0 { Se e[1]; void operator delete(void* p, unsigned int n) { fn_000f3500(0, p, n); } };
template<class T> struct RP { T* p; RP() : p(0) {} RP(T* q) : p(q) { if (p) p->add(); } RP(const RP& o) : p(o.p) { if (p) p->add(); } void rel() { if (p) { if (p->dec() == 0) delete p; p = 0; } } ~RP() { if (p) { if (p->dec() == 0) delete p; p = 0; } } RP& operator=(const RP& o) { if (this != &o) { if (p) { if (p->dec() == 0) delete p; p = 0; } p = o.p; if (p) p->add(); } return *this; } };
typedef RP<C20> R20; typedef RP<C12> R12;
struct OV { virtual void v0(); virtual void del(); Rc0 n; void add() { n.add(); } };
struct ROV { OV* p; ROV() : p(0) {} void rel() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ~ROV() { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } } ROV& operator=(const ROV& o) { if (this != &o) { if (p) { if (p->n.dec() == 0) p->del(); p = 0; } p = o.p; if (p) p->n.add(); } return *this; } };
extern "C" { void fn_00032f00(void*); void fn_00bc3740(void*); }
struct Pc { void* o; }; struct Rch { Pc* p; ~Rch() { if (p) { fn_00032f00(p->o); p = 0; } } };
struct Ha { void* h; Ha() : h(0) {} ~Ha() { if (h) { fn_00bc3740(h); h = 0; } } };
struct T4 { u32 z; ROV a, b; R20 c; ~T4() {} };
typedef vector float vf4;
struct M64 { u32 a[15]; u32 n; void clr() { __builtin_memset(this, 0, sizeof(*this)); } };
struct T3 { u8 k0 : 2, k : 6; u8 b, c; }; struct TT { char h[20]; T3 t[22]; u32 gk(u32 i) const { return t[i].k; } const T3* gt(u32 i) const { return &t[i]; } }; extern "C" { extern const vf4 g_011c93c0; extern int zz; } TT g_011b4018; extern "C" { }
static inline u32 kk(u32 i) { return g_011b4018.t[i].k; }
struct S { char p[256]; T4 t; char q[80]; vf4 v[22]; u64 fl : 1, fr : 63; char q2[28]; u32 k740; char q3[200]; u32 k944; M64 m; 
void rs() { k740 = 0; m.clr(); fl = 0; k944 = 0; const vf4* c1 = &g_011c93c0; const T3* p = g_011b4018.t; for (u32 i = 0; i < 22; i++) { vf4* d = &v[i]; if (p->k == 1) *d = *c1; else *d = (vf4)(vector signed int){0, 0, 0, 0}; p++; } } };
extern "C" void fn_001b55f4(S* s, const T4* o) { s->t = *o;  s->rs(); }
