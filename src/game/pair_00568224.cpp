#include "wkc2.h"
extern "C" { void* fn_00bc2f30(void*, int, u32); struct B { char p[2088]; u32 a;  }; struct A { char p[142124]; B b; };
extern "C" void fn_00568224(A* a) { B* b = &a->b; fn_00bc2f30(b, -1, 2092); b->a = 0; } }
