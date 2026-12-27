#include "wkc2.h"
struct U { char z[404]; void* q; }; struct S { char z[70720]; u32 a, b, c, d, e, f; bool on; }; extern "C" { void fn_00053060(U*, void*, u32);
extern "C" void fn_0075cbe4(S* s, U* u) { void* q = u->q; if (!s->on) return; fn_00053060(u, q, s->a); for (int i = 0; i < 8; i++) fn_00053060(u, q, s->b + i); for (int i = 0; i < 13; i++) fn_00053060(u, q, s->c + i); for (int i = 0; i < 2; i++) { fn_00053060(u, q, s->d + i); fn_00053060(u, q, s->e + i); } for (int i = 0; i < 2; i++) fn_00053060(u, q, s->f + i); s->on = 0; } }
