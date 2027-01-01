extern "C" void stub_any();
#include "wkc2.h"
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); int fn_0105b268(void*); void fn_00bcc1d0(const char*, int); }
struct T_00b3374c { u32 n; int x[5]; u32 i; int z; int m[6]; int m2[8]; int c[2]; int k; };
static inline void dn(T_00b3374c* t) { int r = fn_0105af08(t->m2, 0); if (r) fn_00bcc1d0("sys_lwmutex_lock %x\n", r); if (t->k == 0) __asm__ volatile ("tw 31,1,1"); t->k--; r = fn_0105b268(t->c); if (r) fn_00bcc1d0("sys_lwcond_signal %x\n", r); r = fn_0105af28(t->m2); if (r) fn_00bcc1d0("sys_lwmutex_unlock %x\n", r); }
static inline void nx(T_00b3374c* t) { fn_0105af08(t->m, 0); t->i = (t->i + 1) % t->n; fn_0105af28(t->m); }
void f_00b3374c(T_00b3374c* t) { nx(t); dn(t); }
// as ._Z10f_00b3374cP10T_00b3374c 00b3374c
