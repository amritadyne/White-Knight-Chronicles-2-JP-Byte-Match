#include "wkc2.h"
extern int zz_dead, zz_dead2;
struct E { short id; char p[3]; u8 on; char q[2]; }; struct R { u32 z[2]; u32 t; u32 y[4]; }; struct LL { E e[80]; int fr() { for (int i = 0; i < 80; i++) if (!e[i].on) return i; return -1; } }; struct TT { char p[17968]; R r[80]; u32 y; LL l; }; struct S { TT* t; };
extern "C" {
extern "C" int fn_00577368(S* s) { { int k_ = zz_dead + zz_dead2; k_++; } { int k_ = zz_dead + zz_dead2; k_++; } { int k_ = zz_dead + zz_dead2; k_++; } { int k_ = zz_dead + zz_dead2; k_++; } { int k_ = zz_dead + zz_dead2; k_++; } S* qs_ = s; TT* t = qs_->t; LL* l = &t->l;for (u32 i = 0; i < 80; i++) if (!l->e[i].on) return i; int m = -1; int i = 0; int b = -1; for (; i < 80; i++) { short k = l->e[i].id; if (k >= 0 && m > t->r[k].t) { m = t->r[k].t; b = i;} } return b; }
}
