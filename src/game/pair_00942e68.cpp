#include "wkc2.h"
struct H { u32* p; u32 o; void* get() { return (void*)(*p + o); } }; struct V { char p[48]; int k; }; struct S { char p[184]; H h; char p1[224]; int q[4]; float f; int k; }; extern "C" void fn_009372c4(void*, void*); extern "C" void fn_00936fc0(void*, float); extern "C" void fn_00941450(void*, void*); 
extern "C" void fn_00942e68(S* s, V* v) { fn_009372c4(v, &s->q); fn_00936fc0(v, s->f); v->k = s->k; H* h = &s->h; fn_00941450((void*)(*h->p + h->o), v); }
