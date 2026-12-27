#include "wkc2.h"
struct W { char z[404]; void* q; }; struct T { char z[272]; W w; }; struct S { char z[36]; T* t; char k[84]; u32 a; }; extern "C" { void fn_00bc83f0(W*, void*, u32, void*); void fn_00bc8090(void*);
extern "C" void fn_0092dec0(S* s, void* b, int c) { W* w = &s->t->w; void* q = w->q; fn_00bc83f0(w, q, s->a, (void*)b); fn_00bc83f0(w, q, s->a + 1, (void*)b); if (c) fn_00bc8090(s->k); } }
