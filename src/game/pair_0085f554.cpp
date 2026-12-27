#include "wkc2.h"
#include "wkc2.h"
struct S { char p[120]; u32 c; char q[56]; int k; char r[42]; u16 n; }; struct W { char p[404]; u32 v; }; extern "C" void fn_00bc8110(W*, u32, u32, int, int);
extern "C" void fn_0085f554(S* s, W* w, u8 on) { if (s->k >= 0) return; u32 v = w->v; fn_00bc8110(w, v, 49, 1, on); for (int i = 0; i < s->n; i++) fn_00bc8110(w, v, i + s->c, 1, on); }
