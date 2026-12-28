#include "wkc2.h"
struct P { char p[14716]; int k; }; struct S { char p[70480]; P* m; short a, b; char q[74]; u16 c; char r[214]; bool on; }; extern "C" static void __attribute__((noinline)) stub_0075e8cc(S* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_0075f790(S* p0, void* p1, short p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" static void __attribute__((noinline)) stub_0075e02c(S* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_0075f50c(S* p0, void* p1, short p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

extern "C" {
extern "C" void fn_0075fc1c(S* s, void* m) {  if (!s->on) { __typeof__(s->b) he3_ = s->b; short k = -1; __typeof__(s->a) hq2_ = s->a; if (s->m->k == 3) k = hq2_ + he3_ * 4; stub_0075e8cc(s, m); stub_0075f790(s, m, k); } else { short k = s->c; if (s->m->k != 3) k = -1; stub_0075e02c(s, m); stub_0075f50c(s, m, k); }  }
}
