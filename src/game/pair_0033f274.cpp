#include "wkc2.h"
struct SV { int t; int v; }; extern "C" { int fn_0003f9e4(SV*); float fn_0003fa18(SV*); const char* fn_0003faac(SV*); void fn_0003fab4(SV*, int); } struct GP { char p[4]; };
extern char* g_014a54b8; extern char* g_014fae3c; extern "C" void fn_0006f4c8(void*, int); extern "C" void fn_004ae540(void*); extern "C" int fn_0052a700(void*, int); extern "C" void fn_0052c254(void*, int); struct Q { void a(int k) { fn_0052a700(this, k); } void b(int k) { fn_0052c254(this, k); } }; 
extern "C" int fn_0033f274(SV* v, int n) { if (n > 0) { void* k = (void*)fn_0003f9e4(v); if (k) fn_0006f4c8(k, 2); } char* q = FIELD(char*, g_014fae3c, 132); fn_004ae540(FIELD(char*, FIELD(char*, FIELD(char*, g_014a54b8, 108), 8), 124)); fn_0052a700(q, 4); fn_0052c254(q, 4); return 1; }
