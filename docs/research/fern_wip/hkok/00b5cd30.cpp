extern "C" void stub_any();
#include "wkc2.h"
extern "C" void* fn_00bc8580(void*, const void*, u32);
struct H { int x[3]; int n; }; struct T { int x[10]; char* b; u32 cap; u32 cur; int y; H* h; char* al(u32 n) { u32 q = cur + n; if (cap > q) { char* r = b + cur; cur = q; return r; } return 0; } };
struct R { short a; short n; int d[1]; };
void f(T* t, short id, void* s, u32 n) { R* r = (R*)t->al(8); r->a = id; r->n = n; t->h->n++; fn_00bc8580(r->d, s, n); }
// as ._Z1fP1TsPvj 00b5cd30
