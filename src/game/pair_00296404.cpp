#include "wkc2.h"
struct S1b { char p[264]; void* m; void* get() { return m; } }; struct S0b { u32 z[2]; S1b* s; }; struct Gb { char p[108]; S0b* o; }; extern "C" { extern Gb* g_00296404_0; bool fn_0055b318(void*); u8 fn_00556a88(void*); void* fn_00559880(void*); u8 fn_003d97d0(void*, void*); } inline void* gm() { S0b* a = g_00296404_0->o; if (!a) return 0; S1b* b = a->s; if (!b) return 0; return b->m; } extern "C" static bool __attribute__((noinline)) stub_002961d0(void* p0, u8 p1, void* p2) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

extern "C" {
extern "C" int fn_00296404(void* s, u8 i, void* r) { if (!r || !fn_0055b318(s)) return 0; u8 n = fn_00556a88(s); if (!n) n = 1; if (n <= (u8)i) return 0; void* m = gm(); if (!m) return 0; if (!((fn_003d97d0(m, fn_00559880(s)) >> (u8)i) & 1)) return 0; return stub_002961d0(s, i, r); }
}
