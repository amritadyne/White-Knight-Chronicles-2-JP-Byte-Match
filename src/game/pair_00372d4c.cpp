#include "wkc2.h"
extern "C" struct E { char p[6]; u16 h; char q[12]; }; struct S { E* e; }; extern "C" s16 fn_00372d4c(S* s, u32 m) { s16 c = 0; E* e = s->e; for (s16 i = 0; i < 512; i++, e++) { if (e->h & m) c++; } return c; }
