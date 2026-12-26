extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
extern "C" void stub_any();
typedef long long s64;
extern "C" { static __attribute__((noinline)) int fn_00b75ba0(u64 a0, u64 a1, u32* a2, int a3, u32* a4, u32* a5) { int r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4), "r"(a5)); stub_any(); return r; } }
 extern "C" int fn_0105b008(void*); extern "C" int fn_00b75f94(u64, u64, u64, u64, u16, u16); extern "C" int fn_01059508(u64); extern "C" int fn_01059248(u32, u64, u32); extern "C" int fn_0105ae88(u32, u64, u32);
union W4 { u64 v; struct { u16 a, b, c, d; } s; };
struct E { u8 z[256]; u32 w256, w260; u16 h264; };
struct Q { u8 z[512]; u8 slots[16][128]; E* tab[16]; volatile u64 st; u32 w2632, w2636, w2640, w2644; u8 z2[40]; u8 w2688[4]; };
struct R { u8 z[128]; u64 d[256]; };
int f(Q* q, Q* t, u32* o, u64 v, int fl) { u32 x, y, i; u64 bk[2]; fn_0105b008(bk); int r = fn_00b75ba0((u32)q, (u32)t, &i, 0, &x, &y); if (r) return r; ((R*)(u32)t)->d[i] = v; *o = i; if (!fl) return fn_01059508((u32)q); return r; }
// as ._Z1fP1QS0_Pjyi 00b76130
