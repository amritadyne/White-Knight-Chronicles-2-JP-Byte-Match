// flags: -O2
#include "wkc2.h"
extern "C" { int fn_00bb3234(void (*)()); void* fn_00b900b0(u32); void fn_00bb0c8c(); }
struct N { N* n; void* f; }; extern N* g_01552cc0_;
extern "C" void fn_00bb0aa8(void* f) { if (g_01552cc0_ == 0) fn_00bb3234(&fn_00bb0c8c); N* n = (N*)fn_00b900b0(8); if (n) { n->n = g_01552cc0_; n->f = f; g_01552cc0_ = n; } }
