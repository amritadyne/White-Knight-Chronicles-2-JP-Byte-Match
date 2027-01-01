extern "C" void stub_any();
#include "wkc2.h"
extern "C" { int fn_0105afe8(void*, void*); int fn_0105b1e8(void*, void*, void*); int fn_00bcc1d0(const char*, ...); int fn_0105af68(void*, void*, unsigned long long, int, u32, unsigned long long, const char*); void en() __asm__("fn_en"); }
struct At_00b07594 { u32 p, r; char n; int z; }; struct Ca_00b07594 { char n; int y[1]; }; struct T_00b07594 { unsigned long long id; int m[6]; int c1[2]; int c2[2]; bool b48, b49, b50; unsigned long long g; void* h; };
void f_00b07594(T_00b07594* t, void* h, unsigned long long g) { t->b49 = 0; t->b50 = 0; t->b48 = 0; t->h = h; t->g = g; At_00b07594 a; a.p = 2; a.r = 32; a.n = 0; int r = fn_0105afe8(t->m, &a); if (r) { fn_00bcc1d0("sys_lwmutex_create failed: %d\n", r); __asm__ volatile ("tw 31,1,1"); } Ca_00b07594 c; c.n = 0; fn_0105b1e8(t->c1, t->m, &c); fn_0105b1e8(t->c2, t->m, &c); fn_0105af68(t, (void*)en, (u32)t, 999, 0x20000, 1, "meRenderMngr2 Thread"); }
// as ._Z10f_00b07594P10T_00b07594Pvy 00b07594
