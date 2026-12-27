#include "wkc2.h"
struct G { char z[80]; void* w; }; extern G* g_014fae3c; extern "C" { void fn_006ad24c(void*, char*); void fn_006acf74(void*); }
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc31f0(void*, const char*); void fn_00078b9c(char*); }
struct K { const char* s; }; struct T { char* b; }; extern "C" u32 fn_000782d4(const char*, int*);
extern "C" void fn_006a9338(K* k) { void* w = g_014fae3c->w; if (k->s) { char b[128]; int n; fn_00bc2f30(b, 0, 128); fn_00bc31f0(b, k->s); fn_00078b9c(b); char* p = b; bool on = false; char* e = 0; int c = 0; while (*p) { u32 ch = fn_000782d4(p, &n); if (ch == 32 || ch == 0xe38080) { if (!on) { e = p; on = true; } c += n; } else { c = 0; on = false; } p += n; } if (on) fn_00bc2f30(e, 0, c); fn_006ad24c(w, b); } else fn_006acf74(w); }
