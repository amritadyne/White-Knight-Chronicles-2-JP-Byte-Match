#include "wkc2.h"
static inline bool bw_(bool x) { return x; }

struct L { u32 z; u32 len; }; struct Vc { u32 a; u32 n; }; struct S { char p[54740]; u32 v0, tot; char q[12]; Vc v; char r[36732]; int k91500; char t[2408]; u32 pos, idx, ln; }; extern "C" { L* fn_00bce42c(Vc*, u32); void fn_00bce7a8(void*, char*, u32, u32); }
extern "C" static void __attribute__((noinline)) stub_00010ae0(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static u8 __attribute__((noinline)) stub_00010df0(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_000113a4(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" int fn_00011ce4(S* s) { u32 pos = s->pos; if (!pos) return 0; char b[4]; u32 n = 4; int o = 0; if (pos <= 3) { n = pos; o = 4 - pos; } fn_00bce7a8(&s->v0, b + o, pos - n, n); int k; if (bw_(b[3] >= 0)) k = -1; else if (bw_((b[2] & 0xe0) == 0xc0)) k = -2; else if (bw_((b[1] & 0xf0) == 0xe0)) k = -3; else k = (b[0] & 0xf8) == 0xf0 ? -4 : 0; stub_00010ae0(s, k); if (!stub_00010df0(s)) { s->k91500--; stub_000113a4(s); } return 1; }
