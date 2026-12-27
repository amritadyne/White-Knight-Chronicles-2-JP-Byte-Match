#include "wkc2.h"
struct P2 { int v[2]; void cp(const P2& o) { v[0] = o.v[0]; v[1] = o.v[1]; } }; struct S { char p[2024]; P2 e[19]; u8 n; };
extern "C" void fn_001cf5dc(S* s, const P2* p) { if (s->n < 19) { s->e[s->n].cp(*p); if (s->n < 19) s->n++; } }
