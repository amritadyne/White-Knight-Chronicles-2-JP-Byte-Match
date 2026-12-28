#include "wkc2.h"

#include "wkc2_vmath.h"
#include "wkc2_ppu.h"
extern "C" static u8 __attribute__((noinline)) stub_0021c814(void* p0, void* p1, void* p2, int p3) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; } struct B { char p[48]; vf4 v; }; extern "C" { bool fn_0021d074(void* a, void* b, vf4 v, float f) { B t; bool r = false; if (stub_0021c814(&t, a, b, 0)) { v = vec_sub(t.v, v); v = dot3(v, v); f = f + f; r = f * f >= vec_extract(vec_splat(v, 0), 0); } return r; } }
