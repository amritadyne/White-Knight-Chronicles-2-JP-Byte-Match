#include "wkc2.h"
#include "wkc2.h"
struct S;
struct E { u32 a; u16 b, st; u32 c, d, e; void clr() { __builtin_memset(this, 0, 20); } }; struct R { u32 a; u16 b, st; u32 c, d; u8 k; };
extern "C" { static E* __attribute__((noinline)) stub_000f9420(S* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { static u8 __attribute__((noinline)) stub_000faf54(S* p0, R* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } }
extern "C" { void fn_00bc2ee0(void*, const void*, u32); void fn_00bc2f30(void*, int, u32); void fn_00bc31f0(char*, const char*); }
struct S { char p0[839800]; char d[192]; };
extern "C" int fn_000fb34c(S* s, const void* d) { if (stub_000f9420(s, 41)) return 0; if (stub_000f9420(s, 13)) return 0; if (!d) return 0; R r = { 0 }; r.k = 41; r.st = 0; if (!stub_000faf54(s, &r)) return 0; fn_00bc2ee0(s->d, d, 192); return 1; }
