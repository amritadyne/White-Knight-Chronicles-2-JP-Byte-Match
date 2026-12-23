#include "wkc2_ref.h"

struct Rc { virtual ~Rc(); int n; };
static inline int inc(int* p) { ++*p; return *(volatile int*)p; }
static inline int dec(int* p) { --*p; return *(volatile int*)p; }
struct Rf { Rc* p; Rf(const Rf& o) : p(o.p) { if (p) inc(&p->n); } ~Rf() { if (p && dec(&p->n) == 0) delete p; } };
extern "C" void fn_000f2dc4(Rc*, void*, void*);
extern "C" void fn_001f3d7c(Rf* a, void* b, void* c) { Rf r(*a); fn_000f2dc4(r.p, b, c); }
// as .fn_001f3d7c 001f3d7c
