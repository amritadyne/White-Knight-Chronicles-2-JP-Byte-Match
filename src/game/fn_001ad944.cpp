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
static inline bool nul(Ref<1>& r) { return r.p == 0; }
extern "C" bool fn_001ad944(void* a, Ref<1>& r) { u32 k = g_014a54b8->f100; bool e = fn_000c4ba4(k).p->v2(a, &r); if (nul(r)) { r = fn_000c4ba4(k).p->r; } return e; }
extern "C" bool fn_001adc34(void* a, Ref<1>& r) { u32 k = g_014a54b8->f100; bool e = fn_000c4ba4(k).p->v2(a, &r); if (nul(r)) { r = fn_000c4ba4(k).p->r; } return e; }
extern "C" bool fn_001ae190(void* a, Ref<1>& r) { u32 k = g_014a54b8->f100; bool e = fn_000c4ba4(k).p->v2(a, &r); if (nul(r)) { r = fn_000c4ba4(k).p->r; } return e; }
