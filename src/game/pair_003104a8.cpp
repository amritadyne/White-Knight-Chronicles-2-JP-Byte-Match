#include "wkc2.h"
extern "C" struct N { u32 z; u16 k; }; struct S { char p[540]; N* a; N* b; N* c; }; extern "C" { bool fn_003104a8(S* s, N* n) { if (s->b == n) s->b = 0; if (s->c == n) s->c = 0; if (n == s->a) { s->a = 0; if (n && s->c && s->c->k == n->k) s->a = s->c; else if (n != s->b) s->a = s->b; } else if (!s->c) s->c = s->a; return s->a != 0; } }
