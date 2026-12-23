extern "C" void stub_any();
#include "wkc2.h"
template <class T_00e2b228> struct Ar_00e2b228 { T_00e2b228* d; int n; int cap; T_00e2b228& operator[](int i) { return d[i]; } };
struct X_00e2b228 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void go(void*); };
struct O_00e2b228 { int z[4]; s8 off; X_00e2b228* x() { return (X_00e2b228*)((char*)this + off); } };
struct C_00e2b228 { int y; u8 t; s8 off; O_00e2b228* o() { return (O_00e2b228*)((char*)this + off); } };
struct P_00e2b228 { C_00e2b228* a; C_00e2b228* b; };
extern "C" void fn_00e2b228(void* t, P_00e2b228* p) { if (p->a->t == 3 && p->b->t == 3) return; if (p->a->t == 3) p->a->o()->x()->go(p->b->o()); if (p->b->t == 3) p->b->o()->x()->go(p->a->o()); }
// as .fn_00e2b228 00e2b228
