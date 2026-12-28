// Tells whether a flag byte is clear.
#include "wkc2.h"
struct A { u32 z[5]; u8 b; bool f() const { return b != 0; } }; extern "C" int fn_00c1ae2c(A* p) { return !p->f(); }
