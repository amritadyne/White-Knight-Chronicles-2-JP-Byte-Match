#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; struct E { char p[16]; int a, b; u8 c; char q[2291]; }; struct X { char p[108]; E e[6]; char q[16272 - 108 - 2316 * 6]; int k; E* cur() { return &e[k]; } }; 
extern "C" int fn_0033e7d8(SV* v, int n) { X* x = (X*)FIELD(char*, FIELD(char*, g_014fae3c, 0), 508); E* e = &x->e[x->k]; if (n > 0) fn_0003fab4(v++, e->a); if (n > 1) fn_0003fab4(v++, e->b); if (n > 2) fn_0003fab4(v, e->c); return 1; }
