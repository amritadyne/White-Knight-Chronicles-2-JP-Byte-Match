extern "C" void stub_any();
#include "wkc2_lock.h"
struct Q_00cabcd0 { int w[9]; int f36; int f40; u16 h[8]; int y[7]; struct E_00cabcd0 { int w; int z[4]; } e[20]; };
struct T_00cabcd0 : HkLock { Q_00cabcd0* q; int z60, z64; int n; int y72[19]; void* a[13]; int n200; int y204[78]; s8 cur; char z517[147]; int id[20]; };
extern "C" void fn_00cb67b8(void*, int);
extern "C" u32 fn_00cabcd0(T_00cabcd0* t) { t->lock(); Q_00cabcd0* q = t->q; for (int i = 0; i < t->n; i++) if (q->e[i].w) { t->unlock(); return t->id[i]; } for (int i = 0; i < t->n; i++) if (t->id[i] != -1) { t->unlock(); return t->id[i]; } return 0; }
// as .fn_00cabcd0 00cabcd0
