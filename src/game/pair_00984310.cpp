#include "wkc2.h"
typedef vector float vf; struct M4 { vf a, b, c, d; M4& operator=(const M4& o) { vf x = o.a; vf y = o.b; vf z = o.c; vf w = o.d; a = x; b = y; c = z; d = w; return *this; } }; struct E { M4 m; u32 f; float x, y; u8 k; }; extern "C" static E* __attribute__((noinline)) stub_00980b90(void* p0) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" void fn_00984310(void* s, E* o) { E* e = stub_00980b90(s); if (e) { *e = *o; e->f |= 1; } }
}
