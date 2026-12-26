#include "wkc2.h"
#include "wkc2_ref.h"
extern "C" void stub_any();
extern "C" void fn_00bc4660(void*, int, u32);
extern "C" void fn_000d5c74(void*, Res);
extern "C" void fn_000c50c0(u32, int, void*);
extern "C" void fn_00bc46a0(void*, int, int);
extern "C" void fn_000d50c4(void*, void*, int);
extern "C" void __attribute__((noinline)) stub_004c7154(void*, int, const Res&) { stub_any(); }
struct Gg { char p[100]; u32 f100; }; extern "C" Gg* g_014a54b8;
struct Ov { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual bool v10(void*, int, int); virtual void v11(void*); };
struct A { char p[8]; bool b8; char q[3]; Ov* o; char m[4]; };
static inline bool nul(const Res& r) { return r.p == 0; }
extern "C" void fn_004c84a4(A* t, void* c, const Res& r) { if (!t->b8) return; fn_00bc4660(c, 25, 1); fn_00bc4660(c, 26, 0); fn_00bc4660(c, 27, 0); fn_00bc4660(c, 28, 0); fn_00bc4660(c, 29, 32774); fn_00bc4660(c, 30, 32774); fn_00bc4660(c, 9, 0); fn_00bc4660(c, 10, 0); fn_00bc4660(c, 1, 0); fn_00bc4660(c, 2, 0); fn_00bc4660(c, 13, 0); fn_00bc4660(c, 12, 0x01010101); if (!nul(r)) { { Res a(r.p); stub_004c7154(c, 4, a); } fn_000d5c74(t->m, r); } fn_000c50c0(g_014a54b8->f100, 0, c); if (t->o->v10(c, 0, 1)) { fn_000d50c4(t->m, c, 0); t->o->v11(c); } fn_00bc46a0(c, 4, 0); fn_000d5c74(t->m, Res()); }
