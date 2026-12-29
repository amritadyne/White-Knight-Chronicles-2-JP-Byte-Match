#include "wkc2.h"
struct T; struct K192; struct K64; struct U { char p[276]; int k276; bool is(int k) const { if (k276 == k) return true; return false; } char q[12]; u32 z0:6, f2:2, z1:24; }; struct GG { char p[32]; U* k32; char q[156]; K192* k192; }; extern GG* g_014fae3c; struct W1 { char p[64]; K64* k64; }; extern W1* g_014a54b8;
extern "C" int fn_006545c8(U*, T*);
extern "C" int fn_00bc3920(K64*, int, int);
extern "C" u8 fn_00652820(U*);
extern "C" int fn_00bc6770(K192*, int);
extern "C" int fn_00652bd8(U*, int);
struct T { int k0; };
extern "C" void fn_004c1968(T* s) { U* u = g_014fae3c->k32; fn_006545c8(u, s); u->f2 = 0; int k = s->k0; if (k == 1) { if (u->is(0) || u->is(1)) s->k0 = 2; } else if (k == 2) { u->f2 = 3; } else if (k == 3) { u->f2 = 2; if (u->is(1) || u->is(0)) { K192* w = g_014fae3c->k192; if (w && fn_00652820(u)) fn_00bc6770(w, 1); fn_00652bd8(u, 0); } else if (u->k276 == 3) { K64* k = g_014a54b8->k64; if (k) { K64* j = k; fn_00bc3920(k, 6172, 0); fn_00bc3920(k, 6173, 0); fn_00bc3920(k, 6174, 0); } s->k0 = 0; } } }
