#include "wkc2.h"
#include "wkc2.h"
struct O { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(); virtual void a14(); virtual void a15(); virtual void a16(); virtual void a17(); virtual void a18(); virtual u8 f19(); virtual void b20(); virtual u8 f21(); char z[1276]; u64 z1 : 41; u64 b : 1; u64 z2 : 22; }; struct C { char z[44]; O* o; }; extern C* g_014fae3c;
extern "C" { static u8 __attribute__((noinline)) stub_003209c4(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" int fn_003257ac(void* s) { if (!stub_003209c4(s)) return 0; O* o = g_014fae3c->o; if (o->f21() || !o->f19()) return 0; return o->b; }
