#include "wkc2.h"
#include "wkc2.h"
static inline u32 sw(u32 x) { return ((x << 24) | ((x & 0xff00) << 8)) | (((x >> 8) & 0xff00) | (x >> 24)); }
static inline u16 sh(u16 x) { return (x << 8) | (x >> 8); }
struct S { u16 a, b; u32 c; u32 d[8]; u8 e, f, g, h, i; };
extern "C" void fn_00594eb8(S* d, const S* s) { for (int i = 0; i < 8; i++) d->d[i] = sw(s->d[i]); d->a = sh(s->a); __typeof__(s->b) x_1 = s->b; d->b = sh(x_1); __typeof__(s->c) x_0 = s->c; d->e = s->e; d->f = s->f; d->c = sw(x_0); d->g = s->g; d->h = s->h; d->i = s->i;}
