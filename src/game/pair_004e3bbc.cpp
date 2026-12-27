#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; extern "C" void fn_0001c6e0(void*, int, float); extern "C" int fn_00018c8c(void*, int, int, int); 
extern "C" int fn_004e3bbc(SV* v, int n) { int k = -1; float x = 1.0f; if (n > 0) k = fn_0003f9e4(v++); if (n > 1) x = fn_0003fa18(v); char* p = FIELD(char*, g_014a54b8, 120); int h = fn_00018c8c(p, 5, 0, k); int r = 0; if (h != -1) { fn_0001c6e0(p, h, x); r = 1; } return r; }
