#include "wkc2.h"
extern "C" struct E { const char* s; s8 k; }; struct A { E e[8]; }; struct T { char p[16]; A a; }; extern "C" { extern const T g_009600a8_0; const char* fn_009600a8(void*, int k) { const char* r = 0; if (k >= 0) { A t = g_009600a8_0.a; for (E* p = t.e; (r = p->s) != 0; p++) if (p->k == k) break; } return r; } }
