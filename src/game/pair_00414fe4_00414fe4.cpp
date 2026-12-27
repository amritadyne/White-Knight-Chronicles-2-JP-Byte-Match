#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct Q { char p[264]; void* h; }; struct R { int a, b; Q* q; }; struct G { char p[108]; R* r; }; extern G* g_014a54b8; extern char g_014fa964[]; void fn_003d8e68(void*, void*, s16);u16 __attribute__((noinline)) stub_00414f74(void* a) { g_any++; return g_any; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
extern "C" void fn_00414fe4(void* a, u16 x) { int r = stub_00414f74(a); if (!g_014a54b8->r) return; Q* q = g_014a54b8->r->q; if (!q) return; if (!q->h) return; int v = r; if (v < x) v = x; if (v > 65535) v = 65535; fn_003d8e68(q->h, FIELD(void*, g_014fa964, 88), v); }
