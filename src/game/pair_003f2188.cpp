#include "wkc2.h"
#include "wkc2_vmath.h"
struct P { char p[56]; bool b; }; struct Q { char p[76]; void* t; }; struct R { int a, b; Q* q; }; struct G { char p[108]; R* r; }; extern G* g_014a54b8; extern "C" { P* fn_004682e4(void*, u32, int); u32 fn_000714ac(int); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct A { virtual void a(); virtual void b(); virtual void c(); virtual void d(); virtual u32 e(); char p[16]; u32 x : 24, y : 8; };
extern "C" void fn_003f2188(A* a) { void* t = g_014a54b8->r->q->t; P* p = fn_004682e4(t, a->e(), 0); if (p && (*(u8*)&p->b & 1)) a->x = fn_000714ac(0); }
