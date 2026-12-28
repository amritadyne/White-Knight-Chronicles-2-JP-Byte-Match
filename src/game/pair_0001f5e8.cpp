#include "wkc2.h"
struct E { u32 z, k; char p[26]; u8 u; char q[13]; vector float v; char r[48]; }; struct S { char p[5744]; E e[128]; };
extern "C" {
extern "C" void fn_0001f5e8(S* s, u32 k, vector float v) { for (int i = 0; i < 128; i++) if (s->e[i].u && s->e[i].k == k) { s->e[i].v = v; return; } }
}
