#include "wkc2.h"
struct E { u32 z; int k; u32 y[6]; }; struct S { u32 z[2]; E* e; int n; };
extern "C" {
extern "C" S* fn_002a9dc4(S* s, int k) { if (k) { for (int i = 0; i < s->n; i++) if (s->e[i].k == k) return (S*)(&s->e[i]); } return (S*)(0); }
}
