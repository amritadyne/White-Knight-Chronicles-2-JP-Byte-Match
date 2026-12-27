#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; extern "C" u8 fn_0054d808(); extern "C" u8 fn_000ff0f4(void*); extern "C" u8 fn_000fa5dc(void*); 
extern "C" int fn_0033e224(SV* v) { u8 b = fn_0054d808(); void* q = FIELD(char*, g_014a54b8, 128); u8 r; if (b) r = fn_000ff0f4(q); else r = fn_000fa5dc(q); fn_0003fab4(v, r); return 1; }
