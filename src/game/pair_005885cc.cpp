#include "wkc2.h"
struct E { char p[28]; }; struct St { E e[64]; int n; E* top() { return &e[n - 1]; } }; struct Fl { char p[16]; u32 k; }; struct A0 { u32 z[2]; void* a8; u32 y[3]; Fl* a24; char p[1060]; St s; }; struct Eh; extern "C" { u32 fn_005c0904(E**); bool fn_00560428(void*, u32*, u16, u32); void fn_005c08bc(E*, int); }
extern "C" {
extern "C" inline u16 id(E* e) { return fn_005c0904(&e); } void fn_005885cc(void* s, A0** o) { A0* a = *o; void* m = a->a8; Fl* f = a->a24; St* t = &a->s; if (!a->s.n) return; E* e = t->top(); u16 k = id(e); if (f->k & 1) return; u32 l = 0; if (fn_00560428(m, &l, k, 0xc59975edu)) fn_005c08bc(e, 1); }
}
