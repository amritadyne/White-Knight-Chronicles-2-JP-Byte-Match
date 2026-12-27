#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; struct C { char p[1480]; u64 z : 34; bool f : 1; u64 y : 29; }; 
extern "C" int fn_00341d68(SV* v, int n) { int r = 0; if (n == 1) { bool k = fn_0003f9e4(v) != 0; C* c = (C*)FIELD(char*, g_014fae3c, 44); r = 1; if (c) c->f = k; } return r; }
