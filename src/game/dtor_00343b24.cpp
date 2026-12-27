#include "wkc2_ref.h"

struct X_00343b24 { char p[12]; X_00343b24() __asm__("fn_00556538"); X_00343b24(const X_00343b24&); ~X_00343b24() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
struct Q_00343b24 { char p[17]; u8 b : 7, c : 1; };
extern "C" { u32 fn_002e9830(u32); X_00343b24 fn_00552830(u32); u8 fn_00557194(X_00343b24*); Q_00343b24* fn_00238b28(void*, u32); void fn_0068b1c0(void*); void fn_00310900(void*); }
struct Gg_00343b24 { u32 a; char p[32]; void* q; char z[60]; void* u; char y[52]; void* v; };
extern Gg_00343b24* G_g;
extern "C" int fn_00343b24() { void* u = G_g->u; u32 m = G_g->a; X_00343b24 x = fn_00552830(fn_002e9830(m)); if (fn_0055b318(&x)) { if (fn_00557194(&x)) { Q_00343b24* q = fn_00238b28(G_g->v, fn_002e9830(m)); if (q && q->c) { if (G_g->q) fn_0068b1c0(G_g->q); } } else fn_00310900(u); } return 1; }
// as .fn_00343b24 00343b24
