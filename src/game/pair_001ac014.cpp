#include "wkc2.h"
struct G { char p[40]; u8 on; }; extern "C" { extern G* g_001ac014_0; } struct S0 { char p[1000]; }; extern "C" { u8 g_001ac014_1[64]; } struct V4 { float x, y, z, w; }; extern "C" void fn_000d9708(void*, int, V4);
extern "C" {
extern "C" void fn_001ac014() { struct Q { char z[66257]; bool b; }; Q* f = (Q*)g_001ac014_1; if (f->b) { u8 on = g_001ac014_0->on; if (!on) { V4 v; v.z = 0; v.y = 0; v.x = 0; v.w = 1.0f; fn_000d9708(g_001ac014_1, 0, v); f->b = on; } } }
}
