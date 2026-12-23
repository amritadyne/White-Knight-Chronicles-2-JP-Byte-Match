extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct X { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void go(void*); };
struct O { int z[4]; s8 off; X* x() { return (X*)((char*)this + off); } };
struct C { int y; u8 t; s8 off; O* o() { return (O*)((char*)this + off); } };
struct P { C* a; C* b; };
extern "C" void fn_00e4dc40(void* t, P* p) { if (p->a->t == 3 && p->b->t == 3) return; if (p->a->t == 3) p->a->o()->x()->go(p->b->o()); if (p->b->t == 3) p->b->o()->x()->go(p->a->o()); }
// as .fn_00e4dc40 00e4dc40
