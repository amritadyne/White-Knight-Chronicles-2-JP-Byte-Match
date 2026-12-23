extern "C" void stub_any();
#include "wkc2.h"
extern "C" void* fn_00bc8580(void*, const void*, u32) throw();
struct U_00b41c8c { int id; int sz; char* s; u32 n; };
struct Q_00b41c8c { char a[2048]; bool b2048; char y[607]; bool b2656; char z[3411]; int id; char w[5848]; char d[1332]; int sz; int dirty; void set(const U_00b41c8c* p) { if (id != p->id) { id = p->id; dirty = 1; b2656 = true; b2048 = true; fn_00bc8580((char*)((u32)this + 11200), p->s, p->n); sz = p->sz; } } }; struct T_00b41c8c { char x[720]; Q_00b41c8c q; };
void f_00b41c8c(T_00b41c8c* t, char* q) { t->q.set((U_00b41c8c*)(q + 16)); }
// as ._Z10f_00b41c8cP10T_00b41c8cPc 00b41c8c
