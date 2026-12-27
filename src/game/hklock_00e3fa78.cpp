extern "C" void stub_any();
#include "wkc2_lock.h"
extern "C" void fn_00c86620(void*, int);
struct E_00e3fa78 { int z[8]; s16 y; u16 idx; u32 a : 18; u32 b : 2; u32 c : 12; };
struct Ar_00e3fa78 { E_00e3fa78** d; int n; int cap; void push(E_00e3fa78* e) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, 4); d[n++] = e; } void push2(E_00e3fa78* e) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, 4); d[n] = e; n++; } };
struct T_00e3fa78 { int w[16]; Ar_00e3fa78 ar; int y[28]; HkLock* l; };
extern "C" void fn_00e3fa78(T_00e3fa78* t, E_00e3fa78* e) { e->b = 0; t->l->lock(); if (e->idx == 0xffff) { Ar_00e3fa78& r = t->ar; e->idx = r.n; r.push(e); } t->l->unlock(); }
// as .fn_00e3fa78 00e3fa78
