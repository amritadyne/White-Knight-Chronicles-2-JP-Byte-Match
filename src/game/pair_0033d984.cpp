#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; extern "C" char* fn_0040b90c(void*); 
extern "C" int fn_0033d984(SV* v, int n) { char* p = fn_0040b90c(FIELD(char*, FIELD(char*, FIELD(char*, g_014a54b8, 108), 8), 260)); int r; switch (fn_0003f9e4(v)) { case 0: r = FIELD(int, p, 32); break; case 1: r = FIELD(int, p, 68); break; case 2: r = FIELD(int, p, 104); break; case 3: r = FIELD(int, p, 128); break; default: r = 0; } if (n > 1) fn_0003fab4(v + 1, r); return 1; }
