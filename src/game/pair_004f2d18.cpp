#include "wkc2.h"
struct arg { u32 a, b; }; struct color { union { struct { float x, y, z, w; }; float v[4]; }; color() {} color(float a, float b, float c, float d) : x(a), y(b), z(c), w(d) {} }; static inline color normalized(const color& c) { return color(c.v[0] / 255.0f, c.v[1] / 255.0f, c.v[2] / 255.0f, c.v[3] / 255.0f); }
extern "C" { int fn_0003f9e4(arg*); float fn_0003fa18(arg*); static void* __attribute__((noinline)) stub_004e11c4() { void* r; __asm__ volatile ("" : "=r"(r)); return r; } }
struct L { int a; color c; int z[3]; }; struct St { char p[4192]; L l[10]; L m[10]; };
extern "C" int fn_004f2d18(arg* a) { int i = fn_0003f9e4(a++); color c; c.x = fn_0003fa18(a++); c.y = fn_0003fa18(a++); c.z = fn_0003fa18(a++); c.w = fn_0003fa18(a++); St* s = (St*)stub_004e11c4(); s->l[i].c = normalized(c); s->m[i].c = normalized(c); return 1; }
