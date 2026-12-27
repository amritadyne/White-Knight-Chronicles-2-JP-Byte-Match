extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" { void fn_00bc37a0(void*); void fn_00bc3740(void*); int fn_00035700(u32); void fn_00035734(u32, int*, int*); void* fn_00bc7820(void*, u32, u32, const char*, int); void fn_00035ad4(u32); void fn_00035cc0(u32); }
extern const char g_s[];
struct H_004d5e20 { void* p; H_004d5e20(void* q) : p(q) { if (p) fn_00bc37a0(p); } ~H_004d5e20() { rel(); } void rel() { if (p) { fn_00bc3740(p); p = 0; } } H_004d5e20& operator=(const H_004d5e20& o) { if (this != &o) { rel(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
struct K_004d5e20 { K_004d5e20() __asm__("fn_00bc39e0"); char c[32]; };
struct D_004d5e20 { char q[8]; H_004d5e20 h; char z[548]; int a; };
extern "C" void fn_004d5e20(D_004d5e20* d) { if (d->a != -1) { int r = fn_00035700(d->a); if (r == 6) { int x, y; fn_00035734(d->a, &x, &y); K_004d5e20 k; d->h = H_004d5e20(fn_00bc7820(&k, x, y, g_s, 0)); } else if (r >= 0) return; fn_00035ad4(d->a); d->a = -1; } }
// as .fn_004d5e20 004d5e20
