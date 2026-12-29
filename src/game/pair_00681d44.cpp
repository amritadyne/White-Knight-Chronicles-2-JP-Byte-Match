#include "wkc2.h"
struct Y; struct X; struct N { char p[404]; Y* k404; };
extern "C" int fn_00048e64(N*, u32, int);
extern "C" void fn_0004cf10(N*, Y*, u32, X*, int);
extern "C" void fn_0004e784(N*, Y*, u32, s16);
extern "C" void fn_00050414(N*, Y*, u32, s16, float, int);
extern "C" void fn_0004fb48(N*, Y*, u32, float, float, float, int);
struct T4 { s16 h0, h2; }; static const struct { T4 a[9]; u32 b[3]; } tt = {{{-20,90},{-20,148},{-20,206},{-20,264},{-20,322},{-20,380},{-20,438},{-20,496},{-20,554}},{88,89,0}};  struct S5 { char p[4520]; float f4520, f4524; }; struct S { char p[36]; S5* k36; char p1[80]; u32 k120; char p2[518]; s16 h642; };

extern "C" void fn_00681d44(S* s, N* n, X* x) { if (n) { Y* y = n->k404; float b = s->k36->f4520, a = s->k36->f4524; for (const u32* p = tt.b; *p; p++) fn_0004cf10(n, y, fn_00048e64(n, *p, 100) + 9, x, 1); fn_0004e784(n, y, s->k120 + 9, tt.a[s->h642].h0 - 100); fn_00050414(n, y, s->k120 + 9, tt.a[s->h642].h0 + 20, b + b, 8); fn_0004fb48(n, y, s->k120 + 9, 0.0f, 1.0f, a, 4); } }
