#include "wkc2.h"
struct Hd { u32 k0, k4; }; struct E { Hd* h[8]; u32 v[8]; u32 k64; char k68[4]; }; struct S { char p[16]; E* k16; char q[12]; int k32; };
extern "C" static u8 __attribute__((noinline)) stub_0046d628(void* p0, u32 p1) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" bool fn_0046d668(S* s, u32 id, u32 k, u32* out) { int n = s->k32; E* e = s->k16; bool r = true; for (int i = 0; i != n; i++, e++) { u8 z = stub_0046d628(e->k68, k); for (int j = 0; j < e->k64; j++) if (e->h[j]->k4 == id) { if (z) { *out = e->v[j]; return true; } r = false; break; } } return r; }
