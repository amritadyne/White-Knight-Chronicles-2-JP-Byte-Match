#include "wkc2.h"
extern "C" { extern u32 g_any; struct Q { char p[264]; void* h; }; struct R { int a, b; Q* q; }; struct G { char p[108]; R* r; }; extern G* g_014a54b8; extern char g_014fa964[]; void fn_003d8e68(void*, void*, s16); u16 __attribute__((noinline)) stub_004155f4(void* a) { g_any++; return g_any; }
extern "C" void fn_00415664(void* a, u16 x) { u16 r = stub_004155f4(a); if (!g_014a54b8->r) return; Q* q = g_014a54b8->r->q; if (!q) return; int v = r + x; if (v > 9999) v = 9999; if (!q->h) return; fn_003d8e68(q->h, FIELD(void*, g_014fa964, 112), v); } }
