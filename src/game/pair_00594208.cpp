#include "wkc2.h"
static inline u16 sw(u16 v) { return (v << 8) | (v >> 8); } struct E { u16 a, b; }; struct S { E e[8]; };
extern "C" {
extern "C" static inline void cp(E* d, const E* s) { u16 a = sw(s->a), b = sw(s->b); d->b = b; d->a = a; } void fn_00594208(S* d, const S* s) { for (int i = 0; i < 8; i++) cp(&d->e[i], &s->e[i]); }
}
