#include "wkc2_ref.h"

struct Rc_001f407c { virtual ~Rc_001f407c(); int n; };
static inline int inc(int* p) { ++*p; return *(volatile int*)p; }
static inline int dec(int* p) { --*p; return *(volatile int*)p; }
struct Rf_001f407c { Rc_001f407c* p; Rf_001f407c(const Rf_001f407c& o) : p(o.p) { if (p) inc(&p->n); } ~Rf_001f407c() { if (p && dec(&p->n) == 0) delete p; } };
struct Rz_001f407c { void* p; ~Rz_001f407c(); };
extern "C" Rz_001f407c fn_000f1ee4(Rc_001f407c*, void*);
extern "C" void* fn_00bc37b0(void*);
extern "C" Rz_001f407c fn_001f407c(Rf_001f407c* a, void* b) { Rf_001f407c r(*a); return fn_000f1ee4(r.p, fn_00bc37b0(b)); }
// as .fn_001f407c 001f407c
