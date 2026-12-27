extern "C" void stub_any();
#include "wkc2_lock.h"
struct Q_00cabb30 { int w[9]; int f36; int f40; u16 h[8]; int y[7]; struct E_00cabb30 { int w; int z[4]; } e[20]; };
struct T_00cabb30 : HkLock { Q_00cabb30* q; int z60, z64; int n; int y72[19]; void* a[13]; int n200; int y204[78]; s8 cur; char z517[147]; int id[20]; };
extern "C" void fn_00cb67b8(void*, int);
extern "C" void fn_00cabb30(T_00cabb30* t, int v) { t->lock(); Q_00cabb30* q = t->q; q->f40 = v; if (v == 0) { for (int i = 0; i < t->n200; i++) { int c = q->h[i]; q->h[i] = 0; while (c > 0) { c--; fn_00cb67b8(t->a[i], 1); } } } t->unlock(); }
// as .fn_00cabb30 00cabb30
