#include "wkc2.h"
struct E { char p[16]; u32 a; int z; u32 b; u32 c; };extern "C" { static E* __attribute__((noinline)) stub_0096d0e0(void* p0, int p1) { E* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } } 
extern "C" u32 fn_0096d18c(void* s, int k, u32 t) { E* e = stub_0096d0e0(s, k); if (!(u32)e) return 0; switch (t) { case 0: return e->a; case 1: return e->b; case 2: return e->c; } return 0; }
