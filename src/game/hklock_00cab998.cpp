extern "C" void stub_any();
#include "wkc2_lock.h"
struct Q_00cab998 { int w[9]; int f36; int f40; u16 h[8]; int y[7]; struct E_00cab998 { int w; int z[4]; } e[20]; };
struct T_00cab998 : HkLock { Q_00cab998* q; int z60, z64; int n; int y72[19]; void* a[13]; int n200; int y204[78]; s8 cur; char z517[147]; int id[20]; };
extern "C" void fn_00cb67b8(void*, int);
extern "C" void fn_00cab998(T_00cab998* t, int v) { t->lock(); Q_00cab998* q = t->q; q->f36 = v; if (q->h[t->cur] != 0) { q->h[t->cur]--; fn_00cb67b8(t->a[t->cur], 1); } t->unlock(); }
// as .fn_00cab998 00cab998
