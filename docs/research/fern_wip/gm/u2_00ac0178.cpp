#include "wkc2.h"
extern "C" { int fn_00bc8710(const char*); int fn_00bcdd80(const char*, const char*, u32); }
struct T { char z[248]; int n; const char* s[8]; u32 l[8]; };
u32 f(T* t, const char* s) { u32 r = fn_00bc8710(s); int n = t->n; for (u32 i = 0; n != i; i++) { u32 k = r - t->l[i]; if (r > t->l[i] && !fn_00bcdd80(t->s[i], s + k, t->l[i])) { r = k; break; } } return r; }
// as ._Z1fP1TPKc 00ac0178
