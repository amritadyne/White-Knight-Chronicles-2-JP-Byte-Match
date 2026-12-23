extern "C" void stub_any();
#include "wkc2.h"
extern "C" void* fn_00bc8580(void*, const void*, u32) throw();
struct U { int id; int sz; char* s; u32 n; };
struct Q { char a[2048]; bool b2048; char y[607]; bool b2656; char z[3411]; int id; char w[5848]; char d[1332]; int sz; int dirty; void set(const U* p) { if (id != p->id) { id = p->id; dirty = 1; b2656 = true; b2048 = true; fn_00bc8580((char*)((u32)this + 11200), p->s, p->n); sz = p->sz; } } }; struct T { char x[720]; Q q; };
void f(T* t, char* q) { t->q.set((U*)(q + 16)); }
// as ._Z1fP1TPc 00b41c8c
