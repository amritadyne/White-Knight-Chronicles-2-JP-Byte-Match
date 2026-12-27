#include "wkc2_ref.h"

struct Rc_001f3f2c { virtual ~Rc_001f3f2c(); int n; };
static inline int inc(int* p) { ++*p; return *(volatile int*)p; }
static inline int dec(int* p) { --*p; return *(volatile int*)p; }
struct Rf_001f3f2c { Rc_001f3f2c* p; Rf_001f3f2c(const Rf_001f3f2c& o) : p(o.p) { if (p) inc(&p->n); } ~Rf_001f3f2c() { if (p && dec(&p->n) == 0) delete p; } };
struct Rz_001f3f2c { void* p; ~Rz_001f3f2c(); };
extern "C" Rz_001f3f2c fn_000f1ee4(Rc_001f3f2c*, void*);
extern "C" Rz_001f3f2c fn_001f3f2c(Rf_001f3f2c* a, void* b) { Rf_001f3f2c r(*a); return fn_000f1ee4(r.p, b); }
// as .fn_001f3f2c 001f3f2c
