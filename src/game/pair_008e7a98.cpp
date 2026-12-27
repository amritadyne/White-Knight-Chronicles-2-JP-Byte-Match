#include "wkc2.h"
struct S { char p[36]; void* h; char q[15606]; u16 i; }; struct T { char p[404]; void* c; }; extern u32 g_008e7a98_0[]; extern "C" void* fn_008df030(void*, u32); extern "C" void fn_00bc8660(void*, void*, int, int, void*, int);
extern "C" void fn_008e7a98(S* s, T* t) { void* c = t->c; fn_00bc8660(t, c, 203, 0, fn_008df030(s->h, g_008e7a98_0[s->i - 1]), 0x10000200); }
