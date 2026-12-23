#include "wkc2.h"
void operator delete(void* p) throw() __asm__("fn_01056574");

struct O { ~O() __asm__("fn_00c28dac"); int a; };
struct Bs { virtual ~Bs() __asm__("fn_004c65fc"); char p[44]; };
struct D : Bs { O* o; virtual ~D(); };
D::~D() { delete o; }
// as ._ZN1DD0Ev 004d3b7c
