#include "wkc2.h"
#include "wkc2.h"
struct G5 { char z[3180]; int on; }; extern G5 g_0152f7d8; extern "C" u32 fn_00a152bc(int, void*, int, int, void*);
extern "C" u32 __attribute__((noinline)) stub_00a13f14(int* a) { u32 r; asm volatile("" : "=r"(r) : "r"(a) : "memory"); return r; }
extern "C" u32 fn_00a144a4(int k, void* p, void* q) { if (g_0152f7d8.on != 1) return 5; if ((u32)(k + 1) <= 1) return 2; if (k < 0) { u32 r = stub_00a13f14(&k); if (r) return r; } u32 r = fn_00a152bc(k, p, 0, 0, q); if (r == 0 || r == 53006) return 0; return r; }
