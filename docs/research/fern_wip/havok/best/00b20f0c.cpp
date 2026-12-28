#include "wkc2.h"
extern "C" int fn_00bc97a0(const char*, const char*);
struct N { int x[3]; const char* s; }; struct V { u8 x; int n; N** d; }; struct T { int x[10]; V v; };
N* f(T* t, const char* s) { V* v = &t->v; N** e = v->d + v->n; N** i = v->d; if (i != e) { do { N* n = *i; ++i; const char* q = n->s; if (s) { if (q && !fn_00bc97a0(q, s)) return n; } else if (!q) return n; } while (i != e); } return 0; }
// as ._Z1fP1TPKc 00b20f0c
