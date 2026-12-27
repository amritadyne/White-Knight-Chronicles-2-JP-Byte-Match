#include "wkc2.h"
#include "wkc2_ref.h"
struct K { u32 a, b, c; };
struct Ob { virtual void v0(void*, u32); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); };
extern "C" void stub_any();
extern "C" K fn_0002b48c(int);
extern "C" void* fn_0002b9a0(K, u32, int);
extern "C" void fn_0002b8ec(K, void*, u32);
extern "C" Ob* fn_00bc4a10(void*);
extern "C" void __attribute__((noinline)) stub_000dd880(void*, void*, int) { stub_any(); }
extern "C" int __attribute__((noinline)) stub_000de118(void*, Res, K) { __asm__(""); return 0; }
extern "C" int __attribute__((noinline)) stub_000ddbdc(void*) { stub_any(); return 0; }
extern "C" int __attribute__((noinline)) stub_000ddac0(void*, void*) { stub_any(); return 0; }
extern "C" void __attribute__((noinline)) stub_000dd954(void*) { stub_any(); }
struct H { int h; int b, c; }; struct A { char p[356]; u32 f356; };
extern "C" int fn_000de30c(A* t, Res r, H h, void* a, void* b, u32 n) { void* p = fn_0002b9a0(fn_0002b48c(h.h), n, 0); stub_000dd880(t, p, n); int e = stub_000de118(t, r, fn_0002b48c(h.h)); if (e != 0) { fn_0002b8ec(fn_0002b48c(h.h), p, n); return -1; } if (stub_000ddbdc(t) != 0) { fn_0002b8ec(fn_0002b48c(h.h), p, n); return -2; } if (stub_000ddac0(t, b) < 0) { fn_0002b8ec(fn_0002b48c(h.h), p, n); return -3; } u32 v = t->f356; stub_000dd954(t); Ob* o = fn_00bc4a10(a); o->v0(p, v); o->v4(); fn_0002b8ec(fn_0002b48c(h.h), p, n); return 0; }
