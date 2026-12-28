#include "wkc2.h"
struct E { char p[16]; u32 k; char q[12]; }; struct S { char p[272]; E e[16]; u16 n; };
extern "C" {
extern "C" E* fn_009564c8(S* s, u32 k) { S* qs_ = s; for (u16 i = 0; i != qs_->n; i++) { E* e = &qs_->e[i]; if (e->k == k) return e; } return 0; }
}
