#include "wkc2.h"
struct V { u32 k; float a, b, c; }; struct S { u32 z; V a, b; float d, dd; }; template <class T> inline const T& mxx(const T& a, const T& b) { return !(a < b) ? a : b; } extern "C" static void __attribute__((noinline)) stub_0018a7c0(S* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_0018cc48(S* s, float d, V* a, V* b) { stub_0018a7c0(s); if ((int)a->k == -1 || (int)b->k == -1) return; s->a = *a; s->b = *b; float t = mxx(d, 0.0f); s->d = t; s->dd = t * t; }
}
