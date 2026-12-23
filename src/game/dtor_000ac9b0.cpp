#include "wkc2_ref.h"

struct Rt_000ac9b0 { virtual ~Rt_000ac9b0() {} };
struct Em_000ac9b0 : Rt_000ac9b0 {};
extern "C" { void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3c70(void*, u32); void fn_00bc3a10(u32); void fn_00bc3a40(void*); }
struct Vd_000ac9b0 { virtual ~Vd_000ac9b0(); };
struct Wk_000ac9b0 { int a, b; void* c; };
struct D_000ac9b0 : Em_000ac9b0 { int a; Vd_000ac9b0* q; int c, d, n; int e[3]; Wk_000ac9b0* w; int g[3]; Vd_000ac9b0* v[8]; virtual ~D_000ac9b0(); };
D_000ac9b0::~D_000ac9b0() { delete q; if (w->c) { fn_00bc3a20(fn_00096b70()); fn_00bc3c70(fn_00096b70(), (u32)w); fn_00bc3a10((u32)w); fn_00bc3a40(fn_00096b70()); } q = 0; for (int i = 0; i < n; i++) if (v[i]) { delete v[i]; v[i] = 0; } n = 0; }
// as ._ZN10D_000ac9b0D1Ev 000ac9b0
