#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct Q { char p[76]; void* t; }; struct R { int a, b; Q* q; }; struct G { char p[108]; R* r; }; extern G* g_014a54b8; struct P { char p[32]; u32 z : 24; bool x : 1; bool y : 1; }; P* fn_004695c8(void*, void*, int); struct O;O* __attribute__((noinline)) stub_003e447c(void* a, u16 b) { return ((O**)a)[b + 8]; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct O { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void* id(); }; struct A { char p[22]; u16 n; u16 cnt() const { return n; } };
extern "C" int fn_003ee64c(A* a) { R* r = g_014a54b8->r; if (r) { Q* q = r->q; if (q) { void* t = q->t; if (t) { for (int i = 0; i < a->cnt(); i++) { O* o = stub_003e447c(a, i); if (o) { P* p = fn_004695c8(t, o->id(), 0); if (p && ((u8*)p)[8] == 16) return 1; } } } } } return 0; }
