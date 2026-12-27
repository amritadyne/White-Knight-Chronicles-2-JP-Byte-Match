extern "C" void stub_any();
#include "wkc2.h"
template <class T_00e4dd88> struct Ar_00e4dd88 { T_00e4dd88* d; int n; int cap; T_00e4dd88& operator[](int i) { return d[i]; } };
struct X_00e4dd88 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void go(void*); };
struct O_00e4dd88 { int z[4]; s8 off; X_00e4dd88* x() { return (X_00e4dd88*)((char*)this + off); } };
struct C_00e4dd88 { int y; u8 t; s8 off; O_00e4dd88* o() { return (O_00e4dd88*)((char*)this + off); } };
struct P_00e4dd88 { C_00e4dd88* a; C_00e4dd88* b; };
extern "C" void fn_00e4dd88(void* t, P_00e4dd88* p) { if (p->a->t == 3 && p->b->t == 3) return; if (p->a->t == 3) p->a->o()->x()->go(p->b->o()); if (p->b->t == 3) p->b->o()->x()->go(p->a->o()); }
// as .fn_00e4dd88 00e4dd88
