#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; extern "C" void fn_0001c818(void*, float); 
extern "C" int fn_00340b94(SV* v, int n) { float x = 0.0f; if (n > 0) x = fn_0003fa18(v); fn_0001c818(FIELD(char*, g_014a54b8, 120), x); return 1; }
