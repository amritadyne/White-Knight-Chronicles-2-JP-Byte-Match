#include "wkc2.h"

struct T1 { char p[8]; void* k8; char p0[252]; void* k264; void* k268; char p1[12]; void* k284; }; struct T3 { u32 z[2]; T1* k8; u32 z1; u8 b16; }; struct SN; struct Mg { char p[4]; }; struct GG { char p[108]; T3* k108; char p1[16]; char* k128; char* k132; char p2[8]; SN* k144; }; extern GG* g_014a54b8;
extern const u8 g_0152df1a, g_0152df6c, g_0152df6d;
extern "C" static void* __attribute__((noinline)) stub_000f9420(void* p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static u8 __attribute__((noinline)) stub_000fa5b0(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
struct E0 { char p[276]; u16 k276; }; extern E0** g_014fae3c; extern int g_014a6300;
#define FF(T, o) (*(T*)((char*)s + (o)))
struct FB { u64 a : 48; u64 b : 1; u64 c : 15; };
extern "C" void fn_00105de0() { if (g_0152df1a || !g_0152df6c || !g_0152df6d) return; void* s = g_014a54b8->k128; void* a = stub_000f9420(s, 10); void* b = stub_000f9420(s, 9); void* c = stub_000f9420(s, 12); void* d = stub_000f9420(s, 15); void* e = stub_000f9420(s, 28); u16 n = 305; if (*g_014fae3c) n = (*g_014fae3c)->k276;  if ((a || b || (u16)n == 305) && !c && !d && !e) { if (!(a || b)) if ((u16)n == 305) if (stub_000fa5b0(s)) return; } else if ((u16)n != 321 || stub_000f9420(s, 51) || FF(u8, 856004)) return;  if (!g_014a6300) g_014a6300 = 4400; FF(FB, 856760).b = 1; }
