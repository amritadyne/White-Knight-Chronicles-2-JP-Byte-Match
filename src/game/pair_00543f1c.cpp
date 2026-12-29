#include "wkc2.h"
struct V { float x, y, z, w; }; struct T { u16 a, b, c, d; };
struct S; extern "C" static bool __attribute__((noinline)) stub_00543c18(struct S* p0) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" char* fn_00541c7c(S*, int);
extern "C" T* fn_00541c3c(S*, u16);
extern "C" static bool __attribute__((noinline)) stub_00543e6c(void* p0, void* p1, void* p2, void* p3, float* p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4) : "memory"); return *(bool*)p4; }
extern "C" bool fn_00543f1c(S* s, u16* o, void* a, u16* l, int n) { if (!stub_00543c18(s)) return false; *o = 0xffff; char* v = fn_00541c7c(s, 0); float m = 10000000.0f; int k = n; for (int i = 0; i < n; i++) { T* t = fn_00541c3c(s, l[i]); float d; if (stub_00543e6c(a, v + t->a * 16, v + t->b * 16, v + t->c * 16, &d)) { if (d < m) { m = d; k = i; } } } if (k < n) { *o = l[k]; return true; } return false; }
