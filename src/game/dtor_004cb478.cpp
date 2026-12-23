extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" { void fn_00bc37a0(void*); void fn_00bc3740(void*); int fn_00035700(u32); void fn_00035734(u32, int*, int*); void* fn_00bc7820(void*, u32, u32, const char*, int); void fn_00035ad4(u32); void fn_00035cc0(u32); }
extern const char g_s[];
struct H_004cb478 { void* p; H_004cb478(void* q) : p(q) { if (p) fn_00bc37a0(p); } ~H_004cb478() { rel(); } void rel() { if (p) { fn_00bc3740(p); p = 0; } } H_004cb478& operator=(const H_004cb478& o) { if (this != &o) { rel(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
struct K_004cb478 { K_004cb478() __asm__("fn_00bc39e0"); char c[32]; };
struct D_004cb478 { char q[72]; H_004cb478 h; int a, b; };
extern "C" void fn_004cb478(D_004cb478* d) { if (fn_00035700(d->a) == 6) { int x, y; fn_00035734(d->a, &x, &y); K_004cb478 k; d->h = H_004cb478(fn_00bc7820(&k, x, y, g_s, 0)); fn_00035ad4(d->a); d->a = -1; fn_00035cc0(d->b); d->b = -1; } }
// as .fn_004cb478 004cb478
