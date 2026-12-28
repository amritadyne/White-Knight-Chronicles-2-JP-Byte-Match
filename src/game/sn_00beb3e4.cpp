// Destructor of an object holding a small owning array.
#include "wkc2.h"
void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void fn_00085244(void*);
struct E { char p[160]; ~E() __asm__("fn_0018af00"); };
struct VB { E* p; u32 n; u32 a, b; ~VB() { union { u32 u; VB* v; } x; x.v = this; VB* t = (VB*)x.u; t->n = 0; t->a = 0; t->b = 0; t->p = 0; } };
struct VM : VB { static void destroy(E* e, u32 i) { for (; i != 0; --i) { e->~E(); ++e; } } void clear() { if (p) { E* e = p; for (u32 i = n; i != 0; --i) { e->~E(); ++e; } } n = 0; a = 0; b = 0; p = 0; } };
struct V : VM { ~V() { clear(); } };
struct Bs { virtual void k(); virtual ~Bs() { fn_00085244(this); } char q[36]; };
struct Obj : Bs { V v; virtual ~Obj() { } };
extern "C" void fn_00beb3e4(Obj* o) { o->Obj::~Obj(); operator delete(o); }
