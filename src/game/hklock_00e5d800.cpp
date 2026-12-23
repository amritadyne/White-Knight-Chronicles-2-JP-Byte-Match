extern "C" void stub_any();
#include "wkc2.h"
template <class T_00e5d800> struct Ar_00e5d800 { T_00e5d800* d; int n; int cap; T_00e5d800& operator[](int i) { return d[i]; } };
struct W_00e5d800 { int z[34]; int a, b; int lk; int y; u8 q; int x; int k; };
struct T_00e5d800 { int z[17]; void* s; };
struct R_00e5d800 { int z[2]; W_00e5d800* w; };
extern "C" { void fn_00e0c700(W_00e5d800*, void*); void fn_00e3f518(W_00e5d800*, T_00e5d800*); void fn_00e05df0(W_00e5d800*); void fn_00e05e24(W_00e5d800*); }
extern "C" void fn_00e5d800(T_00e5d800* t, R_00e5d800* r) { W_00e5d800* w = r->w; w->lk++; fn_00e0c700(w, t->s); fn_00e3f518(w, t); if (--w->lk == 0 && !w->q) { if (w->a) fn_00e05e24(w); if (w->k == 1 && w->b) fn_00e05df0(w); } }
// as .fn_00e5d800 00e5d800
