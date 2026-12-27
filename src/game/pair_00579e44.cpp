#include "wkc2.h"
struct E { u16 h; char p[3]; u8 k; }; struct T; struct S { int z[3]; T* t; }; extern "C" E* fn_00575a50(T*, u32); 
extern "C" void fn_00579e44(S* s) { T* t = s->t; for (u32 i = 0; i < 80; i++) { E* e = fn_00575a50(t, i); if ((s16)e->h >= 0 && (e->k == 1 || e->k == 3)) e->k = 0; } }
