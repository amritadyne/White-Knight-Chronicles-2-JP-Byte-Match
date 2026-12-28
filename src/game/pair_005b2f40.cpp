#include "wkc2.h"
static char pad_005b2f40[8]; extern "C" void* stub_pad_005b2f40() { return pad_005b2f40; } struct KK { u32 a, b, c, d; }; extern "C" { extern KK g_005b2f40_1; } struct A { const char* n; int len; int ty; int v; A(const char* x, int l, int y) : n(x), len(l), ty(y), v(0) {} }; template<int N> struct AT { A a[N]; KK k; }; extern "C" { void* fn_0054bbc8(); const char* fn_005b2308(void*, u32); int fn_00bc2f00(const char*); struct I8 { u32 v[8]; }; extern const I8 g_005b2f40_2; }
extern "C" {
extern "C" void* fn_005b2f40(void* s) { static AT<7> k = {{A("Init", 4, 2), A("Init", 4, 2), A("Init", 4, 2), A("Init", 4, 2), A("Init", 4, 2), A("Init", 4, 6), A("Init", 4, 6)}, g_005b2f40_1}; void* h = fn_0054bbc8(); if (s && h) { I8 d = g_005b2f40_2; A* a = k.a; for (u32* e = d.v; *e; e++, a++) { a->n = fn_005b2308(h, *e); a->len = fn_00bc2f00(a->n); a->ty = 2; } k.a[5].ty = 6; k.a[6].ty = 6; } return &k; }
}
