#include "wkc2.h"
struct E { u32 k, a, b; }; struct S { char p[140]; u16 o; char q[25]; u8 n; };
extern "C" {
extern "C" E* fn_002218a8(S* s, u32 k) { u32 h_ = (u32)(s->o); if (h_) { E* e = (E*)((char*)s + h_); E* n = e + s->n; for (; e != n; e++) if (e->k == k) return e; } return 0; }
}
