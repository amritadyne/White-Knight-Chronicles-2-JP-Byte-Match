#include "wkc2.h"
#include "wkc2.h"
struct E { u16 k; int id; u64 y0 : 48, y48 : 1, y49 : 15; char z[5632]; }; struct S { char p0[272]; E e[40]; char p1[45492]; char m[4]; };
extern "C" { static void __attribute__((noinline)) stub_00293ac8(S* p0, E* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); } }
struct PQ { void* a; int b; }; extern "C" { static void __attribute__((noinline)) stub_00293df4(S* p0, E* p1, PQ* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); } }
extern "C" { void** fn_00189e78(u16); int fn_002386b4(void*); void fn_002914a0(void*, u16); }
extern "C" void fn_00295568(S* s, u32 i, int b) { if (i < 40) { E* e = &s->e[i]; stub_00293ac8(s, e); void** r = fn_00189e78(e->k); PQ q; q.a = r; q.b = b; stub_00293df4(s, e, &q); if (fn_002386b4(*r)) e->y48 = 0; else e->y48 = 1; fn_002914a0(s->m, i); } }
