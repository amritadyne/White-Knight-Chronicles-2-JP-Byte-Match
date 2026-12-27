#include "wkc2.h"
// the function starts at 4 mod 16 in the original file
__asm__(".text\n\tnop\n");
struct N { u32 f0; N* f4; u32 f8, f12, f16, f20, f24, f28; inline void in() { f12 = 0; f8 = 0; f0 = 0; f16 = 0; f20 = 0; f28 = 0; f4 = 0; f24 = 0; } }; struct H { N* n; }; struct T { int x[4]; char* b; int y[5]; char* c; inline N* al() { if (!c) c = b; char* a = (char*)(((u32)c + 7) & ~7); c = a + 32; return (N*)a; } };
N* f(T* t, H* h) { N* n = t->al(); n->in(); if (h) { if (h->n) { N* o = h->n; h->n = n; n->f4 = o; } else h->n = n; } return n; }
// as ._Z1fP1TP1H 00b6bb54
