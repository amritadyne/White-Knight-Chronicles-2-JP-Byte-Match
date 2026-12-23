#include "wkc2_ref.h"

struct Rc { virtual ~Rc(); int n; };
static inline int inc(int* p) { ++*p; return *(volatile int*)p; }
static inline int dec(int* p) { --*p; return *(volatile int*)p; }
struct Rf { Rc* p; Rf(const Rf& o) : p(o.p) { if (p) inc(&p->n); } ~Rf() { if (p && dec(&p->n) == 0) delete p; } };
struct Rz { void* p; ~Rz(); };
extern "C" Rz fn_000f1ee4(Rc*, void*);
extern "C" Rz fn_001f3f2c(Rf* a, void* b) { Rf r(*a); return fn_000f1ee4(r.p, b); }
// as .fn_001f3f2c 001f3f2c
