#include "wkc2.h"
struct S1 { float p[3]; }; struct S0 { S1* a; }; struct S { S0* a; };
extern "C" static u32 __attribute__((noinline)) stub_00431834(S* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static int stub_00431684(S* p0, int p1) __attribute__((pure));
extern "C" static int __attribute__((noinline)) stub_00431684(S* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static u8 __attribute__((noinline)) stub_00431c98(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" float fn_00433464(S* s) { float d = s->a->a->p[2]; u32 h = stub_00431834(s); if (h == 0x66F4509A) { float v = (s16)stub_00431684(s, 0); if (v <= 0.0f) v = 0.0f; return v; } if (h == 0x3F1BA056) { float v = (s16)stub_00431684(s, 1); if (v <= 0.0f) v = 0.0f; return v; } u32 k = stub_00431c98(s); bool z = false; if (k == 6) z = true; else if (k == 5) z = true; else if (k == 9) z = true; else if (h == 0x5ED69A0E) z = true; else if (h == 0x59BB5E17) z = true; else if (h == 0x2C1D68F5) z = true; if (z) { float v = (s16)stub_00431684(s, 3); if (v != 0.0f) { if (v < 0.0f) v = 0.0f; return v; } } return d; }
