extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
extern "C" void stub_any();
typedef long long s64;
extern "C" { static __attribute__((noinline)) int stub_fn_00b75ba0(u64 a0, u64 a1, u32* a2, int a3, u32* a4, u32* a5) { int r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4), "r"(a5)); stub_any(); return r; } }
 extern "C" int fn_0105b008(void*); extern "C" int fn_00b75f94(u64, u64, u64, u64, u16, u16); extern "C" int fn_01059508(u64); extern "C" int fn_01059248(u32, u64, u32); extern "C" int fn_0105ae88(u32, u64, u32);
union W4_00b75f94 { u64 v; struct { u16 a, b, c, d; } s; };
struct E_00b75f94 { u8 z[256]; u32 w256, w260; u16 h264; };
struct Q_00b75f94 { u8 z[512]; u8 slots[16][128]; E_00b75f94* tab[16]; volatile u64 st; u32 w2632, w2636, w2640, w2644; u8 z2[40]; u8 w2688[4]; };
struct R_00b75f94 { u8 z[128]; u64 d[256]; };
extern "C" { static __attribute__((noinline)) int stub_fn_00b759a4(u64 a0, u64 a1, u32 a2, u32 a3, u64 a4, u16 a5, u16 a6) { int r; __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4), "r"(a5), "r"(a6)); stub_any(); return r; } }

int f_00b75f94(Q_00b75f94* q, R_00b75f94* t, u32 a, u32 e, u16 c, u16 g) { u32 x, y, i; u64 bk[2]; fn_0105b008(bk); int r = stub_fn_00b75ba0((u32)q, (u32)t, &i, 0, &x, &y); if (r) return r; ((R_00b75f94*)t)->d[i] = 10; r = stub_fn_00b75ba0((u32)q, (u32)t, &i, 1, &x, &y); if (r) return r; stub_fn_00b759a4((u32)t, (u32)a, x, y, e, c, g); __lwsync(); ((R_00b75f94*)t)->d[i] = ((u32)a & ~7ULL); return fn_01059508((u32)q); }
// as ._Z10f_00b75f94P10Q_00b75f94P10R_00b75f94jjtt 00b75f94
