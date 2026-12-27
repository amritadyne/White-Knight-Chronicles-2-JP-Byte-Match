#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { GP() {} char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; extern "C" int* fn_0040c58c(void*); 
extern "C" int fn_0033dee8(SV* v, int n) { u32 i = 0; int* p = fn_0040c58c(FIELD(char*, FIELD(char*, FIELD(char*, g_014a54b8, 108), 8), 260)); while (i != n && i != 8) { fn_0003fab4(v++, p[i]); i++; } return 1;}
