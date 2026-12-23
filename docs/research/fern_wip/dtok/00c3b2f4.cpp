#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
struct Obj { virtual ~Obj(); int n; };
static inline void dec(volatile int* n) { --*n; }
static inline int get(volatile int* n) { return *n; }
struct Ref { Obj* p; ~Ref() { if (p) { dec(&p->n); if (get(&p->n) == 0) delete p; p = 0; } } };
struct Bs { virtual ~Bs() __asm__("fn_000c3960"); char q[20]; };
struct D : Bs { Ref r; virtual ~D(); };
D::~D() {}
// as ._ZN1DD0Ev 00c3b2f4
// as ._ZN1DD1Ev 00c3b3c8
