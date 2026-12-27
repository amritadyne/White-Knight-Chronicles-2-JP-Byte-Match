#include "wkc2.h"
struct RV { RV() {} u32 p; }; struct T { int z[2]; void* k; }; struct Q { u32 a, b; bool any() const { return a || b; } }; struct S { char z[80]; Q q; u8 z1[44]; T* t; }; 
extern "C" u32 fn_0097186c(void* z, S* s) { RV f; f.p = 0; if (s) { if (s->t && s->t->k) f.p = 112; if (s->q.any()) f.p |= 128; } return *(u32*)&f; }
