#include "wkc2.h"
#include "wkc2.h"
template<class T> inline const T& mx(const T& a, const T& b) { return a < b ? b : a; }
template<class T> inline const T& mn(const T& a, const T& b) { return b < a ? b : a; }
struct S { int z; float a, b, c; };
extern "C" { static void __attribute__((noinline)) stub_0018a560(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" void fn_0018a584(S* s, float a, float b, float c) { stub_0018a560(s); if (a <= 0 || b <= 0 || c <= 0) return; s->a = mx(a, 0.0f); s->b = mx(b, 0.0f); s->c = mx(c, 0.0f); }
