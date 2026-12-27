#include "wkc2.h"
// the function starts at 4 mod 16 in the original file
__asm__(".text\n\tnop\n");
struct N_00b6bb54 { N_00b6bb54* f0; u32 f4; u32 f8; u32 f12; u32 f16; u32 f20; u32 f24, f28; inline void in() { f12 = 0; f8 = 0; f0 = 0; f16 = 0; f20 = 0; f28 = 0; f4 = 0; f24 = 0; } }; struct H_00b6bb54 { N_00b6bb54* n; }; struct T_00b6bb54 { int x[4]; char* b; int y[5]; char* c; inline N_00b6bb54* al() { if (!c) c = b; char* a = (char*)(((u32)c + 7) & ~7); c = a + 32; return (N_00b6bb54*)a; } };
N_00b6bb54* f_00b6bb54(T_00b6bb54* t, H_00b6bb54* h) { N_00b6bb54* n = t->al(); n->in(); if (h) { if (h->n) { N_00b6bb54* o = h->n; h->n = n; n->f4 = (__typeof__(n->f4))o; } else h->n = n; } return n; }
// as ._Z10f_00b6bb54P10T_00b6bb54P10H_00b6bb54 00b6bb54
