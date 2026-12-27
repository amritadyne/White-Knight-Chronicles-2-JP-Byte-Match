#include "wkc2.h"
extern "C" { static int __attribute__((noinline)) stub_00415a28(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
struct Q { char p[264]; void* h; }; struct R { int a, b; Q* q; }; struct G { char p[108]; R* r; }; extern "C" { extern G* g_014a54b8; extern char g_014fa964[]; void fn_003d9784(void*, void*, u8); }
extern "C" void fn_0041606c(void* a, u8 x) { u8 r = stub_00415a28(a); if (!g_014a54b8->r) return; Q* q = g_014a54b8->r->q; if (!q) return; if (!q->h) return; int v = r; if (v < x) v = x; if (v > 255) v = 255; fn_003d9784(q->h, FIELD(void*, g_014fa964, 128), v); }
