#include "wkc2.h"
struct O { char p[44]; u32 k; }; struct E { O* o; }; struct T0 { char p[18]; u16 off; u16 y; u16 n; E** arr() { return (E**)((char*)this + off); } }; extern "C" { u8 fn_00bf38d4(E**); void fn_00032e9c(O*); } struct Hd { E* e; Hd(E* x) { e = x; if (x) fn_00032e9c(x->o); } Hd(const Hd&); };
extern "C" {
extern "C" Hd fn_00226344(T0* t, u32 k) { E** a = t->arr(); u16 n = t->n; for (int i = 0; n != i; i++, a++) { if (fn_00bf38d4(a)) continue; E* e = *a; if (e->o->k == k) return Hd(e); } return Hd(0); }
}
