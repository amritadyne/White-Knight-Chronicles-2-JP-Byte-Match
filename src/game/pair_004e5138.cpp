#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; struct I4 { float a, b, c, d; int q[8]; }; struct GD { int z[2]; char* b; }; extern "C" GD g_014fd470; extern "C" void fn_00018d68(I4*); extern "C" void fn_00023be0(void*, int, I4*, int, int); 
extern "C" int fn_004e5138(SV* v) { if (!(FIELD(u8, g_014fd470.b, 4) & 1)) { void* p = FIELD(char*, g_014a54b8, 120); int k = fn_0003f9e4(v); I4 s; fn_00018d68(&s);
s.c = 0;
s.a = 0;
s.d = 0;
 fn_00023be0(p, k, &s, 0, 1); } return 1; }
