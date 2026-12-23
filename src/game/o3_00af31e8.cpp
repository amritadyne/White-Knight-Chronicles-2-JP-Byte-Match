extern "C" void stub_any();
#include "wkc2.h"
template <class T_00af31e8> struct Ar_00af31e8 { T_00af31e8* d; int n; int cap; T_00af31e8& operator[](int i) { return d[i]; } };
struct T_00af31e8;
struct P_00af31e8 { void* o; void (*f)(void*, T_00af31e8*); };
struct L_00af31e8 { u32 n; P_00af31e8* p; void (*g)(void*, T_00af31e8*, int*); void* o; int x; };
extern "C" void fn_00af31e8(T_00af31e8* t, L_00af31e8* l) { u32 n = l->n; for (u32 i = 0; i < n; i++) l->p[i].f(l->p[i].o, t); if (l->g) l->g(l->o, t, &l->x); }
// as .fn_00af31e8 00af31e8
