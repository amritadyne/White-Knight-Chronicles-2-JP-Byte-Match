#include "wkc2.h"
struct E { u8 k0; char p[105]; u8 k106; char q[34]; char k141[15]; u32 k156; u32 k160; }; struct R { char p[1]; u8 k5; char q[32]; }; struct S { u8 k0; u8 p[3]; E e[100]; R r[1]; };
extern "C" void* fn_00bc2ee0(void*, const void*, u32);
extern "C" static u8 __attribute__((noinline)) stub_003f4574(S* p0, u8 p1, u32 p2) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern "C" static u8 __attribute__((noinline)) stub_003f68b8(S* p0, u8 p1, char* p2) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern "C" static int __attribute__((noinline)) stub_003f4524(S* p0, u8 p1, u32 p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern "C" static int __attribute__((noinline)) stub_003f6998(S* p0, u8 p1, char* p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern "C" void fn_003f6a50(S* s, u8 a, E v) { u8 n = s->k0; if (n > 99) return; int h; if (v.k106) h = stub_003f4574(s, a, v.k156); else h = stub_003f68b8(s, a, v.k141); s16 i; if (!h) { i = n; s->k0++; s->r[a].k5++; } else { if (v.k106) i = stub_003f4524(s, a, v.k156); else i = stub_003f6998(s, a, v.k141); } if ((s16)i < 0) return; s->e[(s16)i] = v; s->e[(s16)i].k0 = a; }
