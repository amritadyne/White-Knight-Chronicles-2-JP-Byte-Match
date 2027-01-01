#include "wkc2.h"
#include "wkc2_ref.h"
extern "C" void stub_any();
extern "C" u32 fn_000769b4(const char*, u32, int, int, int, int);
extern "C" u32 fn_00041bd0(void*);
extern "C" Ref<1> fn_001f2288(void*, u32);
struct Gg { char p[36]; void* f36; char q[24]; char* f64; }; extern "C" Gg* g_014dc254; extern "C" char g_011aff30[];
struct B { char p[7392]; Ref<1> r; char q[512]; u32 n; void set(u32 x) { n = x; } };
static inline bool nul(const Ref<1>& r) { return r.p == 0; }
extern "C" int fn_001f03b0(void* a) { u32 h = fn_00041bd0(a); Gg* g = g_014dc254; void* x = g->f36; B* b = (B*)g->f64; u32 n = fn_000769b4(g_011aff30, h, 0, -1, 0, 0); Ref<1> r = fn_001f2288(x, n); if (nul(r)) return 1; b->r = r; b->set(n); return 0; }
