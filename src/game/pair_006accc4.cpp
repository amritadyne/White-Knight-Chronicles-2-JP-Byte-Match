#include "wkc2.h"
struct E { char p[248]; }; struct S { char p[5480]; E e[30]; signed char n, c; }; extern "C" { void fn_00bc2ee0(void*, const void*, u32); void fn_00bc2f30(void*, int, u32); }
extern "C" {
extern "C" void fn_006accc4(S* s) { u32 m = s->n - s->c - 1; for (int i = 0; s->c + 1 + i < s->n; i++) s->e[i] = s->e[s->c + 1 + i]; for (int i = m; i < 30; i++) fn_00bc2f30(&s->e[i], 0, 248); s->n = m; s->c = 0; }
}
