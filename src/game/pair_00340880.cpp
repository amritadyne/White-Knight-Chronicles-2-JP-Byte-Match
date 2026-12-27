#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; struct BT { bool f : 1; u64 y : 63; }; 
extern "C" int fn_00340880(SV* v) { char* a = FIELD(char*, g_014fae3c, 120); if (!a) { fn_0003fab4(v, 0); return 0; } int r = 0; if (FIELD(int, a, 4284)) r = 1; else if (FIELD(int, a, 4324) == 1 && FIELD(BT, a, 6048).f) r = 2; fn_0003fab4(v, r); return 1; }
