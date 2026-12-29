#include "wkc2.h"
struct T1 { char p[260]; void* k260; void* k264; char p1[16]; void* k284; }; struct T3 { u32 z[2]; T1* k8; }; struct SN; struct GG { char p[108]; T3* k108; char p1[20]; void* k132; char p2[8]; SN* k144; }; extern GG* g_014a54b8;
struct R { int k0; u16 k4, k6; }; struct Rx { u32 a; u16 b; }; struct Ms { u16 a; u32 b; };
extern "C" static void __attribute__((noinline)) stub_000ff2c4(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static u8 __attribute__((noinline)) stub_000fdbd8(void* p0, Ms* p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
struct N9 { char p[17458]; s8 k17458; };
extern "C" { void fn_000c09dc(void*, u16, u32, u32, u32, int); void fn_00143db4(int); void fn_00124104(void*, int, int, int); u8 fn_001244dc(void*); u8 fn_0011e2b4(void*); void fn_003f5048(void*); }
#define FF(T, o) (*(T*)((char*)s + (o)))
extern "C" int fn_00104360(void* s, R* r) { switch (r->k6) { case 0: fn_00143db4(7); fn_00124104(FF(void*, 856012), 0, 0, 0); r->k6 = 1; break; case 1: stub_000ff2c4(s); if (fn_001244dc(FF(void*, 856012))) r->k6 = 2; break; case 2: { N9* n = FF(N9*, 856012); s8 k = n->k17458; if (k != -1 && fn_0011e2b4(n)) { if (k == 1) { r->k6 = 3; fn_003f5048(g_014a54b8->k108->k8->k284); } else r->k6 = 3; } break; } case 3: { Ms m; m.a = 34; m.b = 30012; if (stub_000fdbd8(s, &m)) { FF(u16, 716224) = r->k4; FF(u32, 716228) = r->k0; r->k6 = 4; break; } FF(u8, 856764) = 0; fn_000c09dc(s, r->k4, r->k0, 0, 0, 5); return 1; } } return 0; }
