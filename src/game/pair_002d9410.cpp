#include "wkc2.h"
struct T { int z; u32 n; u32 a[1]; u32 f(u32 i) { return n > i ? a[i] : 0; } }; struct H { char p[28]; int o; T* g() { return (T*)((char*)this + o); } }; struct Q { H* h; }; struct R { Q* q; }; struct Z { R* r; }; struct S { R* r; T* g() { return r->q->h->g(); } };
extern "C" u32 fn_002d9410(S* s, u32 i) { T* t = s->g(); if (t->n > i) return t->a[i]; return 0; }
