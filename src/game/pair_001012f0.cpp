#include "wkc2.h"
#include "wkc2.h"
struct S;
struct E { u32 a; u16 b, st; u32 c, d, e; void clr() { __builtin_memset(this, 0, 20); } }; struct R { u32 a; u16 b, st; u32 c, d; u8 k; };
extern "C" { static E* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
struct S { char p0[856012]; void* h; };
extern "C" { u8 fn_0011fe80(void*); u8 fn_0011fcdc(void*); u8 fn_0011fd30(void*); void fn_0011f6bc(void*); void fn_0011e2ac(void*); }
extern "C" int fn_001012f0(S* s) { E* e = stub_000f9420(s, 8); if (!e) return 1; if (!fn_0011fe80(s->h) || !fn_0011fcdc(s->h) || !fn_0011fd30(s->h)) return 0; fn_0011f6bc(s->h); fn_0011e2ac(s->h); e->st = 19; return 1; }
