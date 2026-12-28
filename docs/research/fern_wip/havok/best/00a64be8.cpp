#include "wkc2.h"
struct S4 { u64 a[5]; }; struct Ob { char z[100]; int m_100; }; struct Tt { int z[10]; int m_40, m_44, m_48, m_52; int y[2]; };
extern "C" { int fn_00a59fdc(int, S4*, int*, Ob**, int); void fn_00a62374(Tt*); void* memset(void*, int, u32); }
static void __attribute__((noinline)) stub_00a64970(Tt*, S4*) { __asm__ volatile ("" : : : "memory"); }
void f(int a, int b, int c, int d) { S4 s; int x; Ob* o; memset(&s, 0, 40); int r = fn_00a59fdc(d, &s, &x, &o, 0); if (r == 0 && o) { Tt t; fn_00a62374(&t); t.m_40 = a; t.m_44 = o->m_100; t.m_48 = b; t.m_52 = c; stub_00a64970(&t, &s); } }
// as ._Z1fiiii 00a64be8
