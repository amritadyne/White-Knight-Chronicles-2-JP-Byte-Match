#include "wkc2.h"

#include "wkc2_vmath.h"
typedef void* RR;
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct E { int v; int u; u16 prev; }; struct Pl { u16 n; u16 a, cnt, b; u32 c; E** e; Pl* p() { return this; } E* at(u16 i) { E* r = 0; if (i) r = &(*e)[i - 1]; return r; } }; struct A { char p[40]; Pl z; char q[12]; Pl l; Pl* gl() { return &l; } };
extern "C" RR fn_0020001c(A* a, u32 i) { if (a->z.cnt > i) { Pl* l = &a->l; E* e = l->at(l->n); for (; i != 0; i--) e = a->gl()->at(e->prev); if (e) return (RR)e->v; } return 0; }

