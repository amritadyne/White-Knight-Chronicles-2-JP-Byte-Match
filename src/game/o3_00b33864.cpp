extern "C" void stub_any();
#include "wkc2.h"
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); int fn_0105b268(void*); void fn_00bcc1d0(const char*, int); }
struct E_00b33864 { int a, b; u8 k; }; struct T_00b33864 { u32 n; int x; E_00b33864* d; int y[4]; u32 i; int m[6]; int m2[6]; int c[2]; int c2[2]; int k; };
static inline void up(T_00b33864* t) { int r = fn_0105af08(t->m2, 0); if (r) fn_00bcc1d0("sys_lwmutex_lock %x\n", r); t->k++; r = fn_0105b268(t->c); if (r) fn_00bcc1d0("sys_lwcond_signal %x\n", r); r = fn_0105af28(t->m2); if (r) fn_00bcc1d0("sys_lwmutex_unlock %x\n", r); }
static inline void nx(T_00b33864* t, u8 v) { fn_0105af08(t->m, 0); E_00b33864* e = &t->d[t->i]; t->i = (t->i + 1) % t->n; e->k = v; fn_0105af28(t->m); }
void f_00b33864(T_00b33864* t, u8 v) { nx(t, v); up(t); }
// as ._Z10f_00b33864P10T_00b33864h 00b33864
