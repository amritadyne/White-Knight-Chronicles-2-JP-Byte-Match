#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; struct BB { int p; u32 z : 10; bool a : 1; bool b : 1; u32 y : 20; }; struct GD { int z[2]; BB* b; }; extern "C" GD g_014fd470; 
extern "C" int fn_004e0e18(SV* v, int n) { bool b = false, a = false; if (n > 0) { a = fn_0003f9e4(v++) != 0; b = fn_0003f9e4(v) != 0; } g_014fd470.b->a = a; g_014fd470.b->b = b; return 1; }
