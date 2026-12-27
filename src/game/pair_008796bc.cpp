#include "wkc2.h"
struct K { u32 a, b, c; }; struct L : K { u32 d; }; struct S { char p0[332]; void* p; }; extern "C" void fn_00bc8a30(void*, int); extern "C" void fn_01056904(K, void*, u32);
extern "C" void fn_008796bc(S* s) { if (s->p) { L l; fn_00bc8a30(&l, 16); K k; k.b = l.b; k.a = l.a; k.c = l.c; fn_01056904(k, s->p, 28672); s->p = 0; } }
