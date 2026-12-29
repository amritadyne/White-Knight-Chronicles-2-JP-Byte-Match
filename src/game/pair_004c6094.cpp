#include "wkc2.h"
struct K { void* a; u32 b, c; K(int) __asm__("fn_0002b48c"); }; void* operator new(unsigned int, K) throw() __asm__("fn_0002baf8"); void* operator new[](unsigned int, K) throw() __asm__("fn_0002ba04"); extern "C" void* fn_0002b9a0(K, u32, int); extern "C" void* fn_00bc2f30(void*, int, u32);
struct E { u32 v[5]; E() __asm__("fn_004c8f70"); }; struct S { char p[16]; u32* k16; E* k20; u16 k24; };
extern "C" void fn_004c6094(S* s, int n) { if (n > 0) { u32 z = n * sizeof(u32); s->k16 = (u32*)operator new[](z, K(14)); E* e = new (K(14)) E[n]; s->k20 = e; fn_00bc2f30(s->k16, 0, z); s->k24 = n; } }
