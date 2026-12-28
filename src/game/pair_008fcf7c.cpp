#include "wkc2.h"
struct E { char p[185]; u8 k; }; struct L4 { E* a; E* e[2]; u16 n; L4() { a = 0; e[0] = 0; e[1] = 0; n = 0; } }; struct S; extern "C" static void* __attribute__((noinline)) stub_008f5bbc(S* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void* __attribute__((noinline,pure)) stub_008f5648(S* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void* __attribute__((noinline)) stub_008fce90(S* p0, u8 p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" void fn_00bcb810(void*, void*, L4*);
extern "C" {
extern "C" void* fn_008fcf7c(S* s, u16 i) { void* a = stub_008f5bbc(s); L4 l; fn_00bcb810(a, stub_008f5648(s), &l); if (l.n) { if (i == 0) return stub_008fce90(s, l.a->k); return stub_008fce90(s, l.e[i - 1]->k); } return 0; }
}
