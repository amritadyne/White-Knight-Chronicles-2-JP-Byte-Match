// fn_001cf7e0: a colour unpacked into a vector returned by value. The
// callee returns the four bytes in one word; they are read through a
// pointer to that word (its address zero-extended), all four converted
// before any store (an inline setter taking four floats), into the hidden
// return slot (r3, zero-extended on entry and returned).
#include "wkc2.h"
extern "C" {
// Defined in the same file in the original (called without a TOC restore);
// a stand-in, skipped by the checker.
static u32 __attribute__((noinline)) stub_001ce464(int p0, int p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
struct rgba_001cf7e0 { u8 r, g, b, a; };
struct vec4_001cf7e0 { float x, y, z, w; };
static inline void set_001cf7e0(vec4_001cf7e0* v, float x, float y, float z, float w) { v->x = x; v->y = y; v->z = z; v->w = w; }
vec4_001cf7e0 fn_001cf7e0(int a1, int a2)
{
    u32 t = stub_001ce464(a1, a2);
    const rgba_001cf7e0* c = (const rgba_001cf7e0*)&t;
    vec4_001cf7e0 v;
    set_001cf7e0(&v, c->r, c->g, c->b, c->a);
    return v;
}
}
