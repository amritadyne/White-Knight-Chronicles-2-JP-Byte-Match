#include "wkc2.h"
extern "C" struct F { int a; char p[20]; int k; char q[80]; int k2; char r[8]; }; struct T { char p[208]; F e[16]; }; struct S { u32 z[2]; T* t; }; extern "C" { int fn_003f4a30(S* s, int k) { T* t = s->t; if (t) for (s16 i = 0; i < 16; i++) { F* e = &t->e[i]; if (__builtin_expect(e->k2 == k, 0)) { if (e->a < 0) return (u16)i; } } return 256; } }
