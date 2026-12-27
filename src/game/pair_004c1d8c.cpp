#include "wkc2.h"
#include "wkc2.h"
struct A { char z[4]; }; struct O { virtual void z0(); virtual void z1(); virtual void z2(); virtual void z3(); virtual void z4(); virtual void z5(); virtual void z6(); virtual void z7(); virtual void z8(); virtual void z9(); virtual void z10(); virtual void z11(); virtual void z12(); virtual void z13(); virtual void ff(); virtual void y15(); virtual void y16(); virtual void y17(); virtual void y18(); virtual u8 gg(); char z[1276]; u64 fl; char q[156]; A a; bool bit() { return (fl >> 26) & 1; } bool t2() { return gg() | bit(); } }; struct G { char z[44]; O* o; }; extern "C" { extern G* g_014fae3c; void fn_004e0134(A*); }
extern "C" void fn_004c1d8c() { O* o = g_014fae3c->o; if (o && o->t2()) o->ff(); fn_004e0134(&o->a); }
