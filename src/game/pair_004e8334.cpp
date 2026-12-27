#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; struct C { char p[1528]; u64 z : 4; bool f : 1; bool g : 1; u64 y : 58; }; 
extern "C" int fn_004e8334(SV* v, int n) { int a = fn_0003f9e4(v++); int b = 0; if (n > 1) b = fn_0003f9e4(v); C* c = (C*)FIELD(char*, g_014fae3c, 136); if (c) { c->f = a == 0; if (b == 1) c->g = a != 0; } return 1; }
