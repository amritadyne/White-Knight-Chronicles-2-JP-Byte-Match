#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; 
extern void* g_014dcb38; struct E { char p[65]; u8 k; bool is(u8 v) const { return k == v; } bool a() const { return k == 1 || k == 2; } bool ok() const { return k == 1 || k == 2 || k == 4 || is(5) || is(6); } }; extern "C" E* fn_00238b28(void*, void*); 
extern "C" int fn_00340058(SV* v) { void* i = (void*)fn_0003f9e4(v++); if (!g_014dcb38) return 0; E* e = fn_00238b28(g_014dcb38, i); bool r = e && e->ok(); fn_0003fab4(v, r); return 1; }
