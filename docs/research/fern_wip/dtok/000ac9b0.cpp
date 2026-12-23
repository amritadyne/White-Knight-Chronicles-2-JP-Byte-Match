#include "wkc2_ref.h"

struct Rt { virtual ~Rt() {} };
struct Em : Rt {};
extern "C" { void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3c70(void*, u32); void fn_00bc3a10(u32); void fn_00bc3a40(void*); }
struct Vd { virtual ~Vd(); };
struct Wk { int a, b; void* c; };
struct D : Em { int a; Vd* q; int c, d, n; int e[3]; Wk* w; int g[3]; Vd* v[8]; virtual ~D(); };
D::~D() { delete q; if (w->c) { fn_00bc3a20(fn_00096b70()); fn_00bc3c70(fn_00096b70(), (u32)w); fn_00bc3a10((u32)w); fn_00bc3a40(fn_00096b70()); } q = 0; for (int i = 0; i < n; i++) if (v[i]) { delete v[i]; v[i] = 0; } n = 0; }
// as ._ZN1DD1Ev 000ac9b0
