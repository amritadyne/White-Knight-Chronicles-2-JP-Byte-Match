#include "wkc2.h"
struct Li; struct Ln { Ln* pv; Ln* nx; Li* l; u32 k12; void clr() { pv = 0; nx = 0; l = 0; k12 = 0; } Ln() { clr(); } ~Ln(); }; struct Li { u32 k0; Ln* hd; Ln* tl; u16 cnt; u16 pw; void rem(Ln* x) { if (hd == x) hd = x->nx; if (tl == x) tl = x->pv; if (x->pv) x->pv->nx = x->nx; if (x->nx) x->nx->pv = x->pv; x->clr(); --cnt; pw = 1; while (cnt > pw) pw <<= 1; for (Ln* n = hd; n; n = n->nx) ; } }; inline Ln::~Ln() { if (l) l->rem(this); k12 = 0; l = 0; nx = 0; pv = 0;  }
extern "C" static void __attribute__((noinline)) stub_00081d74(void* p0) { __asm__ volatile ("" : : "r"(p0) : "memory"); }
extern "C" static void __attribute__((noinline)) stub_00081d8c(void* p0) { __asm__ volatile ("" : : "r"(p0) : "memory"); }
struct D { u32 d[4]; D() { stub_00081d74(this); } ~D() { stub_00081d8c(this); } }; struct Nd { Ln n; D d; };
inline Nd* up(void* p) { Nd t; return (Nd*)((u32)p + (u32)&t - (u32)&t.d); }
extern "C" static Nd* __attribute__((noinline)) stub_00084f00(Nd* p0) { Nd* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
struct S { u32 z; void* k4; };
extern "C" Nd* fn_00085024(S* s) { void* p = s->k4; if (!p) return 0; return stub_00084f00(up(p)); }
