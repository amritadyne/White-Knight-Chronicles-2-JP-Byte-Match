#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; struct U { union { int i; float f; }; u8 t; U() { i = 0; t = 0; } }; struct L { const char* s; union { int i; float f; }; u8 t; L() { i = 0; t = 0; s = 0; } }; extern "C" void fn_00335fa0(void*, L*); 
extern "C" int fn_00342fb8(SV* v, int n, void* o) { if (o) { L l; l.s = fn_0003faac(v++); if (v->t == 1) { l.t = 3; l.f = fn_0003fa18(v); } else if (v->t == 0) { l.t = 2; l.i = fn_0003f9e4(v); } fn_00335fa0(o, &l); return 1; } return 0; }
