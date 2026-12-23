extern "C" void stub_any();
#include "wkc2.h"
template <class T_00af3f1c> struct Ar_00af3f1c { T_00af3f1c* d; int n; int cap; T_00af3f1c& operator[](int i) { return d[i]; } };
struct T_00af3f1c;
struct P_00af3f1c { void* o; void (*f)(void*, T_00af3f1c*); };
struct L_00af3f1c { u32 n; P_00af3f1c* p; void (*g)(void*, T_00af3f1c*, int*); void* o; int x[5]; };
static inline void one(T_00af3f1c* t, L_00af3f1c* l) { u32 n = l->n; for (u32 i = 0; i < n; i++) l->p[i].f(l->p[i].o, t); if (l->g) l->g(l->o, t, l->x); }
extern "C" void fn_00af3f1c(T_00af3f1c* t, L_00af3f1c* l, u32 n) { for (u32 i = 0; i < n; i++, l++) one(t, l); }
// as .fn_00af3f1c 00af3f1c
