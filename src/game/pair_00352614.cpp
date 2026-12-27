#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; struct R { char p[24]; bool f : 1; u32 y : 31; }; extern "C" void* fn_000769b4(const char*, const char*, int, int, int, int); extern "C" R* fn_003103b8(void*, void*); 
extern "C" int fn_00352614(SV* v) { void* o = FIELD(char*, g_014fae3c, 100); void* k; if (v->t == 2) { const char* s = fn_0003faac(v); if (!s) return 1; k = fn_000769b4("", s, 0, -1, 0, 0); } else if (v->t == 0) k = (void*)fn_0003f9e4(v); else return 1; if (k) { R* r = fn_003103b8(o, k); if (r) r->f = true; } return 1; }
