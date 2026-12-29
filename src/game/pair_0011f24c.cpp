#include "wkc2.h"
struct B { u32 z[2]; char d[1028]; s8 st; u8 z1[7]; int n; u32 k1048; }; struct U { u8 on; u32 k4; u32 z[261]; }; struct W { char p[17816]; struct { u8 on; char q[3]; u32 id; char r[1044]; } e[2]; }; struct A { u32 z[6]; int k24; W* k36; }; struct Q9 { u32 z[6]; int k24; void* k28; int k32; };
extern "C" { void* fn_00bc2f30(void*, int, unsigned long); void* fn_00bc2ee0(void*, const void*, unsigned long); }
struct A2 { u32 z[6]; u32 k24; u32 y[2]; W* k36; };
inline int fi(A2* a, W* w) { int i; for (i = 0; i < 2; i++) if (w->e[i].on && w->e[i].id == a->k24) return i; return -1; } inline B* fd(A2* a) { W* w = a->k36; int i = fi(a, w); return i < 0 ? 0 : (B*)&w->e[i]; }
extern "C" void fn_0011f24c(Q9* q, void* z, A2* a) { B* b = fd(a); if (!q) { if (b) b->st = -2; return; } if (!b) return; if (q->k32 != 4 && q->k32 != 0) { b->st = 0; return; } if (!q->k28) { b->st = 1; return; } fn_00bc2f30(b->d, 0, 1024); fn_00bc2ee0(b->d, q->k28, q->k24); b->d[q->k24] = 0; b->n = q->k24 + 1; b->st = 1; }
