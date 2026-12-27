#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" int g_014e17a8;
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
struct Hd { void* p; ~Hd() { if (p) { fn_00bc3740(p); p = 0; } } }; struct D_002aad98 { char q[300]; Hd h; ~D_002aad98(); };
D_002aad98::~D_002aad98() { g_014e17a8 = 0; }
