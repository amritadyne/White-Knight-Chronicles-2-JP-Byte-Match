#include "wkc2.h"
struct E { char p[24]; }; struct S { u32 z; char n[31]; u8 a; char b[11380]; u8 c; char q[3]; u32 d; char q1[16]; E e[32]; u32 f, g; char q2[28]; u16 h; char q3[12]; u8 i; char q4[4]; u8 j; }; extern "C" { void* fn_00bc2f10(void*, const char*, u32); void* fn_00bc2f30(void*, int, u32); void fn_0080e9a4(E*); }
extern "C" {
extern "C" int fn_00805dfc(S* s) { fn_00bc2f10(s->n, "CMenu_ChatMenu_Top", 32); __builtin_memset(&s->a, 0, sizeof(s->a)); s->c = 0; s->d = 0; s->j = 0; for (u64 i = 0; i < 32; i++) fn_0080e9a4(&s->e[i]); s->h = 1; s->f = 0; s->g = 0; s->i = 0; fn_00bc2f30(s->b, 0, 10752); return 1; }
}
