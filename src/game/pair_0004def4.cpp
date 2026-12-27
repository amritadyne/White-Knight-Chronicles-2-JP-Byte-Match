#include "wkc2.h"
#include "wkc2_vmath.h"
struct F4 { float x, y, z, w; } __attribute__((aligned(16))); struct V { vf4 v; V() { } void zero() { v = (vf4){0, 0, 0, 0}; } void set(float x, float y, float z, float w) { vf4 f; F4* p = (F4*)(u32)&f; p->x = x; p->y = y; p->z = z; p->w = w; v = f; } }; struct R { char p[104]; float x, y, z, w; };extern "C" { static R* __attribute__((noinline)) stub_0004ccf0(void* p0, void* p1, void* p2) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; } } 
extern "C" V fn_0004def4(void* a, void* b, void* c) { R* r = stub_0004ccf0(a, b, c); V v; if (r) v.set(r->x, r->y, r->z, r->w); else v.zero(); return v; }
