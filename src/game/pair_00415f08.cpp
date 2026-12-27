#include "wkc2.h"
struct Q { char p[264]; void* h; }; struct R { int a, b; Q* q; }; struct G { char p[108]; R* r; }; extern G* g_014a54b8; extern bool g_0152df47; extern "C" u64 fn_003d54dc(void*, int);
extern "C" u32 fn_00415f08() { u32 r = 0; if (g_0152df47 && g_014a54b8->r && g_014a54b8->r->q && g_014a54b8->r->q->h) { void* h = g_014a54b8->r->q->h; for (int i = 0; i < 1024; i++) r += fn_003d54dc(h, i) & 128 ? 1 : 0; } return r; }
