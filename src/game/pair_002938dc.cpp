#include "wkc2.h"
#include "wkc2.h"
struct C { void* a; char z[108]; void* x; void* y; }; extern C* g_014fae3c;
extern "C" { u8 fn_00bc5370(void*); void fn_002171d4(void*, int, int); void fn_002f63f0(void*, u8); }
extern "C" void fn_002938dc(void*, void*, void*, u8 k) { void* x = g_014fae3c->x; if (x && !fn_00bc5370(g_014fae3c->y)) fn_002171d4(x, 0, 0); fn_002f63f0(g_014fae3c->a, k); }
