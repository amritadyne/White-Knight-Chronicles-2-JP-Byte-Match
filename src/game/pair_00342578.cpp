#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; extern "C" void fn_000c09dc(void*, int, int, int, int, int); extern "C" void fn_00bc53f0(bool); 
extern "C" int fn_00342578(SV* v) { int k = fn_0003f9e4(v); char* r = FIELD(char*, g_014fae3c, 0); if (r && (FIELD(u16, r, 276) == 307 || FIELD(u16, r, 276) == 308)) fn_000c09dc(r, 2, 10304, 0, 0, 5); fn_00bc53f0(k != 0); return 1; }
