extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct T;
struct P { void* o; void (*f)(void*, T*); };
struct L { u32 n; P* p; void (*g)(void*, T*, int*); void* o; int x; };
extern "C" void fn_00af31e8(T* t, L* l) { u32 n = l->n; for (u32 i = 0; i < n; i++) l->p[i].f(l->p[i].o, t); if (l->g) l->g(l->o, t, &l->x); }
// as .fn_00af31e8 00af31e8
