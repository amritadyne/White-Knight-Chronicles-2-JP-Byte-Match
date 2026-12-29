#include "wkc2.h"
struct Sv { u32 t, v; };
extern "C" int fn_0003f9e4(Sv*);
extern "C" float fn_0003fa18(Sv*);
extern "C" const char* fn_0003faac(Sv*);
struct F4 { union { struct { float x, y, z, w; }; float v[4]; }; F4() {} F4(const F4& o) { x = o.x; y = o.y; z = o.z; w = o.w; } };struct W4 { char p[20]; F4 k20; }; struct W1 { char p[124]; W4* k124; }; extern W1* g_014a54b8; struct G8 { char p[4]; u8 b0:7, on:1; }; struct GT { void* k0; void* k4; G8* k8; }; extern GT g_014fd470;
extern "C" void fn_000dbcac(W4*, float, float, float, float, float, float);

extern "C" int fn_004e639c(Sv* a, int n) { if (g_014fd470.k8->on) return 1; u32 x = fn_0003f9e4(a++); float b = -1.0f, c = -1.0f, d = -1.0f, e = 0.0f; if (n > 1) b = fn_0003fa18(a++); if (n > 2) c = fn_0003fa18(a++); if (n > 3) d = fn_0003fa18(a++); if (n > 4) e = fn_0003fa18(a); W4* w = g_014a54b8->k124; F4 v = w->k20; if (b < 0.0f) b = v.x; if (c < 0.0f) c = v.y; if (d < 0.0f) d = v.z; fn_000dbcac(w, x * (1.0f / 30.0f), b, c, d, 0.0f, e); return 1; }
