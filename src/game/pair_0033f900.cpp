#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; extern "C" u8 fn_00526ec0(void*, void*); 
extern "C" int fn_0033f900(SV* v) { int k = fn_0003f9e4(v++); if (fn_00526ec0(FIELD(char*, g_014fae3c, 132), (void*)k)) fn_0003fab4(v, 1); else fn_0003fab4(v, 0); return 1; }
