#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
struct Obj_00c3b2f4 { virtual ~Obj_00c3b2f4(); int n; };
static inline void dec(volatile int* n) { --*n; }
static inline int get(volatile int* n) { return *n; }
struct Ref { Obj_00c3b2f4* p; ~Ref() { if (p) { dec(&p->n); if (get(&p->n) == 0) delete p; p = 0; } } };
struct Bs_00c3b2f4 { virtual ~Bs_00c3b2f4() __asm__("fn_000c3960"); char q[20]; };
struct D_00c3b2f4 : Bs_00c3b2f4 { Ref r; virtual ~D_00c3b2f4(); };
D_00c3b2f4::~D_00c3b2f4() {}
// as ._ZN10D_00c3b2f4D0Ev 00c3b2f4
// as ._ZN10D_00c3b2f4D1Ev 00c3b3c8
