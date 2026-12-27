#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
struct Q { char p[264]; void* h; }; struct R { int a, b; Q* q; }; struct G { char p[108]; R* r; }; extern G* g_014a54b8; extern char g_014fa964[]; void fn_003d9784(void*, void*, u8);u8 __attribute__((noinline)) stub_004159b8(void* a) { g_any++; return g_any; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
extern "C" void fn_00415fd8(void* a, u8 x) { u8 r = stub_004159b8(a); if (!g_014a54b8->r) return; Q* q = g_014a54b8->r->q; if (!q) return; int v = r + x; if (v > 255) v = 255; if (!q->h) return; fn_003d9784(q->h, FIELD(void*, g_014fa964, 124), v); }
