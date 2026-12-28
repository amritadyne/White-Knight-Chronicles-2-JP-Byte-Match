// Grows an array of 236-byte records.
#include "wkc2.h"
extern "C" { void* fn_00bc3440(u32 n, u32 al); void fn_00bc2ee0(void* d, const void* s, u32 n); void fn_00bc3490(void* p, u32 n); }
struct E { u32 w[59]; };
struct A { u32 cap, n; E* p; };
extern "C" void fn_00bdf938(A* a, u32 c)
{
    if (a->cap > c) return; E* q = (E*)fn_00bc3440(c * sizeof(E), 16); fn_00bc2ee0(q, a->p, a->n * sizeof(E)); if (a->p) fn_00bc3490(a->p, a->cap * sizeof(E)); a->p = q; a->cap = c;
}
