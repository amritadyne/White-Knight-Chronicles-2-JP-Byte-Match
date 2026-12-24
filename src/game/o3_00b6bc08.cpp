extern "C" void stub_any();
#include "wkc2.h"
struct N_00b6bc08 { u32 f0, f4, f8, f12, f16, f20, f24, f28, f32; N_00b6bc08* f36; u32 f40, f44; inline void in() { f0 = 1; f4 = 0; f8 = 0; f12 = 0; f16 = 0; f20 = 0; f24 = 0; f28 = 0; f32 = 0; f36 = 0; f40 = 0; f44 = 0; } }; struct H_00b6bc08 { int x[8]; N_00b6bc08* n; }; struct T_00b6bc08 { int x[4]; char* b; int y[2]; N_00b6bc08* l; int z[2]; char* c; inline N_00b6bc08* al() { if (!c) c = b; char* a = (char*)(((u32)c + 15) & ~15); c = a + 48; return (N_00b6bc08*)a; } };
N_00b6bc08* f_00b6bc08(T_00b6bc08* t, H_00b6bc08* h) { N_00b6bc08* n = t->al(); n->in(); if (h) { if (h->n) { N_00b6bc08* o = h->n; h->n = n; n->f36 = o; } else h->n = n; } if (!t->l) t->l = n; return n; }
// as ._Z10f_00b6bc08P10T_00b6bc08P10H_00b6bc08 00b6bc08
