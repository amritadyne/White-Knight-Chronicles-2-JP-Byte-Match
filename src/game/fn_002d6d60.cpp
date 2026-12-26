#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2_ref.h"
extern "C" void* fn_00bc37b0(void*);
struct Vo { volatile int n; virtual void v0(); virtual void v1(); virtual int v2(void*, void*); };
struct Vx { int n; };
struct Vp { void* vt; };
struct Lo { virtual void v0(); virtual void v1(); virtual bool v2(const void*, void*); int n; char q[12]; Ref<1> r;
  int release() { ref_dec(&n); return ref_get(&n); } int rel() { ref_dec(&n); int k = ref_get(&n); if (k == 0) v1(); return k; } bool last() { ref_dec(&n); return ref_get(&n) == 0; } };
struct Vh { Lo* p; void get(void* n, Ref<1>* o) { p->v2(fn_00bc37b0(n), o); } ~Vh() { if (p) { if (p->release() == 0) p->v1(); } } };
struct G { char p[100]; u32 f100; }; extern "C" G* g_014a54b8;
extern "C" Vh fn_000c4ba4(u32);
extern "C" Ref<1> fn_000c5f88(u32, const char*);
extern "C" int fn_002d6d60(void* z, void* a, Ref<1>& r) { Vh h = fn_000c4ba4(g_014a54b8->f100); if (!h.p->v2(a, &r)) r = fn_000c5f88(g_014a54b8->f100, "debug_error"); return 1; }
