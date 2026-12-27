#include "wkc2.h"
struct S { char p[36]; void* h; char q[63058]; u16 i; }; struct T { char p[404]; void* c; }; extern u32 g_0078d38c_0[]; extern "C" void* fn_006ae4f0(void*, u32); extern "C" void fn_0004ee0c(void*, void*, int, int, void*, int);
extern "C" void fn_0078d38c(S* s, T* t) { void* c = t->c; fn_0004ee0c(t, c, 2372, 0, fn_006ae4f0(s->h, g_0078d38c_0[s->i - 1]), 0x10000200); }
