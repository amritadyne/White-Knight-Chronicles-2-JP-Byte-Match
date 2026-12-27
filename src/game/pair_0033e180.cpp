#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; extern "C" void fn_0040ba10(void*, int*, int*); 
extern "C" int fn_0033e180(SV* v, int n) { int a, b; fn_0040ba10(FIELD(char*, FIELD(char*, FIELD(char*, g_014a54b8, 108), 8), 260), &a, &b); if (n > 0) fn_0003fab4(v++, a); if (n > 1) fn_0003fab4(v, b); return 1; }
