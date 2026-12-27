#include "wkc2.h"
#include "wkc2_vmath.h"
struct S { char p[484]; u16 h; };extern "C" { static bool __attribute__((noinline)) stub_00159ab8(void* p0, void* p1, void* p2, u16 p3) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; } } 
extern "C" void fn_00159c28(S* s, vf4 v, u8* o) { u16 h = 0xffff; bool r = !stub_00159ab8(s, &v, &h, s->h); s->h = h; if (o) *o = r; }
