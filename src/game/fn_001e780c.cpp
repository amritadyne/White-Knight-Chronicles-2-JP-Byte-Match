#include "wkc2.h"
#include "wkc2_ref.h"
extern "C" void stub_any();
extern "C" void fn_00bc39e0(void*);
extern "C" void* fn_00bc39f0(void*);
extern "C" void fn_00bc5bb0(void*, Res, void*, u32);
extern "C" void* fn_00038db0(u32, const char*, u32*);
extern "C" char* fn_00041bd0(void*);
struct Xx { char p[24]; Xx() { fn_00bc39e0(this); } void* get() { return fn_00bc39f0(this); } };
struct H { char p[7460]; Res f7460; bool f7464; }; struct Gg { char p[48]; u32* f48; char q[8]; H* f60; }; extern "C" Gg* g_014dc254;
static inline bool nul(const Res& r) { return r.p == 0; }
static inline bool nu(void* r) { return r == 0; }
extern "C" int fn_001e780c(void* a, int n) { if (n <= 0) return 1; Gg* g = g_014dc254; H* h = g->f60; Res r(h->f7460); const char* nm = fn_00041bd0(a); u32 sz = 0; void* p = fn_00038db0(*g->f48, nm, &sz); if (p) { Xx x; if (nul(r)) r = Res(x.get()); fn_00bc5bb0(&x, r, p, sz); h->f7464 = 1; return 0; } return 1; }
