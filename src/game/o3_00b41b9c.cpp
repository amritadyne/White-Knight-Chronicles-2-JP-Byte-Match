extern "C" void stub_any();
// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
#include "wkc2.h"
extern "C" int fn_00bcdc80(const char*, ...); extern "C" void* fn_00bc8580(void*, const void*, u32);
struct U_00b41b9c { u32 id; u32 sz; void* p; u32 n; };
struct Q_00b41b9c { char x[6072]; u32 id; int z; char y[7168]; int l; int pp[2]; int c, d; };
void f_00b41b9c(char* t, char* a) { Q_00b41b9c* q = (Q_00b41b9c*)(t + 720); U_00b41b9c* p = (U_00b41b9c*)(a + 16); u32 id = p->id; if (q->id == id) return; q->id = id; q->c = 1; q->d = 1; q->z = 0; if (p->sz > 4096) { fn_00bcdc80("fp ucode size over!"); __asm__ volatile ("tw 31,1,1"); } if (p->n > 1024) { fn_00bcdc80("fp info size over!"); __asm__ volatile ("tw 31,1,1"); } fn_00bc8580(t + 7824, (void*)id, p->sz); fn_00bc8580(t + 12944, p->p, p->n); q->l = p->sz; }
// as ._Z10f_00b41b9cPcS_ 00b41b9c
