#include "wkc2.h"
#include "wkc2.h"
enum BB2 { F0, T1 }; struct Nm { char c[32]; void clr() { __builtin_memset(c, 0, 32); } }; struct O { Nm a, b, c; u32 f; };
extern "C" { static O* __attribute__((noinline)) stub_005dadec(void* p0) { O* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" void fn_00bc31f0(char*, const char*);

static inline int rb(BB2 a) { return a; }
extern "C" BB2 fn_005ddaa4(void* s, const char* a, const char* b) { if (a) { O* o = stub_005dadec(s); if (o) { o->b.clr(); o->c.clr(); o->f = 0; o->a.clr(); fn_00bc31f0(o->a.c, a); o->b.clr(); fn_00bc31f0(o->b.c, b); o->f |= 7; return T1; } } return F0; }
