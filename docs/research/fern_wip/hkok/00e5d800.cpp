extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct W { int z[34]; int a, b; int lk; int y; u8 q; int x; int k; };
struct T { int z[17]; void* s; };
struct R { int z[2]; W* w; };
extern "C" { void fn_00e0c700(W*, void*); void fn_00e3f518(W*, T*); void fn_00e05df0(W*); void fn_00e05e24(W*); }
extern "C" void fn_00e5d800(T* t, R* r) { W* w = r->w; w->lk++; fn_00e0c700(w, t->s); fn_00e3f518(w, t); if (--w->lk == 0 && !w->q) { if (w->a) fn_00e05e24(w); if (w->k == 1 && w->b) fn_00e05df0(w); } }
// as .fn_00e5d800 00e5d800
