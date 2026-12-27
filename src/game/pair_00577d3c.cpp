#include "wkc2.h"
struct E { int a, b; }; struct Q { E e[32]; int a, b; int n() { if (a < 0 && b < 0) return -1; int c = b - a; if (c < 0) c += 32; return c; } int at(int i) { i += a; if (n() == -1) return -1; return i & 31; } }; struct K { char p[20936]; Q q; }; struct S { K* k; };
extern "C" E* fn_00577d3c(S* s, int i) { Q* q = &s->k->q; return &q->e[q->at(i)]; }
