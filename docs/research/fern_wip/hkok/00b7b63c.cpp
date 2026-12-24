extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { void fn_0105acc8(u8); void fn_00b88480(u32); void fn_00bc8190(void*); static __attribute__((noinline)) void fn_00b7b438(void* t) { __asm__("" : : "r"(t)); stub_any(); } }
struct Vv { virtual ~Vv(); virtual void w(); };
struct Ob : Vv { u32 a4; Vv* p8; u32 h; u32 a16; bool b20, b21; int* p24; int* p28; };
void f(void* t, Ob* o) { fn_00b7b438(t); delete o->p8; if (o->b20) { if (--*o->p24 == 0) { u32 h = o->h; fn_0105acc8(h); fn_00b88480(h); fn_00bc8190(o->p24); } } if (o->b21) { if (--*o->p28 == 0) fn_00bc8190(o->p28); } delete o; }
// as ._Z1fPvP2Ob 00b7b63c
