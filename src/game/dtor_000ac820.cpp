extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" { void* fn_00bc3b50(void* mem, int n, int cls); void fn_00bc3c50(void* mem, void* p, int n, int cls); }
struct tlsr_000ac820 { void* f_0; };
extern __thread tlsr_000ac820 tls_00bdd1b0_0;
struct Hk_000ac820 { int v; u16 sz; };
struct Rt_000ac820 { virtual ~Rt_000ac820() {} };
struct Em_000ac820 : Rt_000ac820 {};
extern "C" { void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3c70(void*, u32); void fn_00bc3a10(u32); void fn_00bc3a40(void*); }
struct Vd_000ac820 { virtual ~Vd_000ac820(); };
struct Wk_000ac820 { int a, b; void* c; };
struct D_000ac820 : Em_000ac820 { void operator delete(void* p) { fn_00bc3c50(tls_00bdd1b0_0.f_0, p, ((Hk_000ac820*)p)->sz, 21); } int a; Vd_000ac820* q; int c, d, n; int e[3]; Wk_000ac820* w; int g[3]; Vd_000ac820* v[8]; virtual ~D_000ac820(); };
D_000ac820::~D_000ac820() { delete q; if (w->c) { fn_00bc3a20(fn_00096b70()); fn_00bc3c70(fn_00096b70(), (u32)w); fn_00bc3a10((u32)w); fn_00bc3a40(fn_00096b70()); } q = 0; for (int i = 0; i < n; i++) if (v[i]) { delete v[i]; v[i] = 0; } n = 0; }
// as ._ZN10D_000ac820D0Ev 000ac820
