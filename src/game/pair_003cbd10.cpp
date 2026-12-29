#include "wkc2.h"
struct W1 { char p[108]; struct T3* k108; char q[16]; struct D8* k128; }; struct T3 { u32 a, b; struct T1* k8; }; extern W1* g_014a54b8;
struct Fl { char c[528]; }; struct A { u32 a; const char* p; u32 k8; u16 k12; }; extern "C" { void fn_0003dd04(Fl*); bool fn_0003f364(Fl*, const char*, const char*); bool fn_0003dda0(Fl*, int); }
struct K4 { char p[8960]; u16 k8960, k8962; char q[64]; u32 k9028; }; struct R2 { u16 k0, k2; A* k4; }; struct TT { char p[36]; u32 k36; }; struct T1 { char p[188]; TT* k188; char q[80]; struct U* k272; }; struct S { u32 k0; K4* k4; bool st(u16 id); };
extern "C" R2* fn_00442960(TT*, u16, int);
extern "C" int fn_00441650(TT*, u16, int);
extern "C" static void __attribute__((noinline)) stub_003cbc20(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static R2* __attribute__((noinline)) stub_003ca358(S* p0, u16 p1) { R2* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
inline bool S::st(u16 id) { if (!this->k4) return 0; this->k4->k8962 = id; R2* r = stub_003ca358(this, id); if (!r) return 0; this->k4->k8960 = r->k2; T3* t = g_014a54b8->k108; if (!t) return 0; T1* u = t->k8; if (!u) return 0; TT* v = u->k188; if (!v) return 0; if (!fn_00441650(v, this->k4->k8962, 0)) return 0; R2* q = fn_00442960(v, this->k4->k8962, 0); if (!q) return 0; if (!v->k36) return 0; this->k4->k9028 = 1200; for (int i = 0; i < this->k4->k8960; i++) this->k4->k9028 += q->k4[i].k12; return 1; }
extern "C" void fn_003cbd10(S* s, u16 id) { if (s->st(id)) stub_003cbc20(s); }
