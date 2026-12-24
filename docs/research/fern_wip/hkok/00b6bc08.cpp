extern "C" void stub_any();
#include "wkc2.h"
struct N { u32 f0, f4, f8, f12, f16, f20, f24, f28, f32; N* f36; u32 f40, f44; inline void in() { f0 = 1; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f20 = 0; f24 = 0; f28 = 0; f32 = 0; f36 = 0; f40 = 0; f44 = 0; } }; struct H { int x[8]; N* n; }; struct T { int x[4]; char* b; int y[2]; N* l; int z[2]; char* c; inline N* al() { if (!c) c = b; char* a = (char*)(((u32)c + 15) & ~15); c = a + 48; return (N*)a; } };
N* f(T* t, H* h) { N* n = t->al(); n->in(); if (h) { if (h->n) { N* o = h->n; h->n = n; n->f36 = o; } else h->n = n; } if (!t->l) t->l = n; return n; }
// as ._Z1fP1TP1H 00b6bc08
