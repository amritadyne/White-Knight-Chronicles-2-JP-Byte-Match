#include "wkc2.h"
#include "wkc2_vmath.h"

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
struct Q { virtual void a(); virtual void b(); virtual void c(); virtual void d(); virtual void e(); char p[28893]; u8 b_[16]; u8 n; void push(int v) { u8 i = n; if (i < 16) { n = i + 1; b_[i] = v; } } }; struct A { int x; Q* q; };
extern "C" void fn_0096dd74(A* a) { if (!a->q) return; a->q->push(2); a->q->e(); }
