#include "wkc2.h"
#include "wkc2.h"
struct E { void* a; void* o; int k; int sz; }; struct S { char p0[4096]; void* h; int z; int n; };
extern "C" { static E* __attribute__((noinline)) stub_009a52f0(S* p0) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" { static void __attribute__((noinline)) stub_009a52c0(E* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { static void __attribute__((noinline)) stub_009a539c(S* p0) { __asm__ volatile ("" : : "r"(p0)); } }
extern "C" { static void __attribute__((noinline)) stub_009a5438(S* p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
extern "C" void* fn_009a56d4(S* s, void* a, int sz) { E* e = stub_009a52f0(s); if (!e) return 0; stub_009a52c0(e); e->o = s->h; e->k++; e->a = a; stub_009a539c(s); int n = sz + 16; if (n & 15) n = (n & ~15) + 16; e->sz = n; stub_009a5438(s, n); s->n++; return e->o;}
