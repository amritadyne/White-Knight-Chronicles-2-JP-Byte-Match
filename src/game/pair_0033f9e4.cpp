#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; extern "C" u8 fn_00526f48(void*, void*); static inline bool ok(void* o, int k) { if (!o) return false; return fn_00526f48(o, (void*)k); } 
extern "C" int fn_0033f9e4(SV* v) { int k = fn_0003f9e4(v++); void* o = FIELD(char*, g_014fae3c, 132); int r; if (ok(o, k)) r = 1; else r = 0; fn_0003fab4(v, r); return 1; }
