#include "wkc2.h"
struct S; struct L1 { char p[128]; L1(); ~L1(); }; extern "C" { void fn_00072690(L1*); void fn_00072618(L1*); void fn_00072614(L1*); bool fn_00072698(L1*, void*, void*); void fn_00bc31f0(void*, L1*) throw(); } inline L1::L1() { fn_00072690(this); } inline L1::~L1() { fn_00072614(this); }
extern "C" {
extern "C" bool fn_0006d0bc(void* s, int, void* a, void* b) { if (s && a) { L1 l; fn_00072618(&l); bool r = fn_00072698(&l, a, b); fn_00bc31f0(s, &l); return r; } return 0; }
}
