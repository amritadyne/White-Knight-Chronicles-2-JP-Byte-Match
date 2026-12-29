#include "wkc2.h"
struct AG { u32 a, b; }; struct QQ { u32 b; u32* p; void* at() { return (void*)(*p + b); } }; struct AA { u32 a; QQ q; };
extern "C" { int fn_00041b4c(AG*); float fn_00041b94(AG*); const char* fn_00041bd0(AG*); u32 fn_00bc37b0(const char*); u32 fn_00bc4e30(void*, u32); u32 fn_00bc4e40(void*); }
struct RH { int k0; void* bs() { return k0 ? ((AA*)k0)->q.at() : 0; } };
struct E28 { u16 a, b, c, d; float f[5]; }; struct W { char p[5952]; E28 e[8]; u8 k6176, k6177; char q[3034]; RH k9212; }; struct GG { char p[60]; W* k60; }; struct TG { GG* g; }; extern TG g_014dc254;
extern "C" static float __attribute__((noinline)) stub_001e2c80(AG* p0) { float r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" int fn_001e506c(AG* a, int n) { if (n != 8) return 1; W* w = g_014dc254.g->k60; void* b = w->k9212.bs(); if (!b) return 0; if (w->k6177 > 7) return 1; E28* e = &w->e[w->k6177]; if (!w->k6176) w->k6176 = 1; e->a = w->k6176 - 1; e->b = fn_00bc4e30(b, fn_00bc37b0(fn_00041bd0(a++))); e->c = fn_00bc4e30(b, fn_00bc37b0(fn_00041bd0(a++))); e->d = fn_00bc4e30(b, fn_00bc37b0(fn_00041bd0(a++))); e->f[0] = stub_001e2c80(a++); e->f[1] = stub_001e2c80(a++); e->f[2] = stub_001e2c80(a++); e->f[3] = 1.0f - (stub_001e2c80(a++) / -90.0f + 2.0f); e->f[4] = 1.0f - (stub_001e2c80(a++) / -90.0f + 2.0f); w->k6177++; return 0; }
