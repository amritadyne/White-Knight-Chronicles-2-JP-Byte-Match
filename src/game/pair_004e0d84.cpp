#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; 
extern "C" int fn_004e0d84(SV* v) { u8 k = fn_0003f9e4(v); if (k > 3) k = 0; FIELD(u8, FIELD(char*, g_014fae3c, 24), 68) = k; return 1; }
