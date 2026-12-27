#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; extern "C" void fn_0001f858(void*, int, int, float, float); 
extern "C" int fn_004e3aa8(SV* v, int n) { int k = fn_0003f9e4(v++); float a = fn_0003fa18(v++); float b = 0.0f; if (n > 2) b = fn_0003fa18(v); fn_0001f858(FIELD(char*, g_014a54b8, 120), k, 2, a, b); return 1; }
