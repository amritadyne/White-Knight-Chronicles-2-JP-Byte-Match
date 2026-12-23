#include "wkc2_ref.h"

struct Rc_001f3d7c { virtual ~Rc_001f3d7c(); int n; };
static inline int inc(int* p) { ++*p; return *(volatile int*)p; }
static inline int dec(int* p) { --*p; return *(volatile int*)p; }
struct Rf_001f3d7c { Rc_001f3d7c* p; Rf_001f3d7c(const Rf_001f3d7c& o) : p(o.p) { if (p) inc(&p->n); } ~Rf_001f3d7c() { if (p && dec(&p->n) == 0) delete p; } };
extern "C" void fn_000f2dc4(Rc_001f3d7c*, void*, void*);
extern "C" void fn_001f3d7c(Rf_001f3d7c* a, void* b, void* c) { Rf_001f3d7c r(*a); fn_000f2dc4(r.p, b, c); }
// as .fn_001f3d7c 001f3d7c
