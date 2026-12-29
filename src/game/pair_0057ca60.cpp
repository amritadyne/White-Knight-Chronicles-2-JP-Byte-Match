#include "wkc2.h"
static inline bool bw_(bool x) { return x; }

struct E { void* v; u32 z[2]; int nx; }; template<class E, int N> struct Ls { E e[N]; int h; int t; int n; E* first() { if (bw_(h < 0 || !n)) return 0; return &e[h]; } E* nx(E* p) { if (p->nx < 0) return 0; return &e[p->nx]; } u32 get(void** o) { u32 i = 0; for (E* p = first(); p; p = nx(p)) { *o++ = p->v; i++; } return i; } }; struct S { char p[31992]; Ls<E, 256> l; }; extern "C" { u32 fn_0057ca60(S* s, u32 o) { return (u32)s->l.get((void**)o); } }