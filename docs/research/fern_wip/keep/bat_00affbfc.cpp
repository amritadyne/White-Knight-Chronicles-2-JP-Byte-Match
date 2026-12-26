#include "wkc2.h"
// the function starts at 12 mod 16 in the original file
__asm__(".text\n\tnop\n\tnop\n\tnop\n");
extern "C" void stub_any();
extern "C" int fn_00b7798c(u8);
struct Sf { u8 f, m; u8 z[6]; u16 w, h; s8 pp; u32 r; };
struct Tf { u8 a, b, c, d, e, g; u8 h, i; u32 o; u32 z0, z1, z2; int r; u32 q0, q1, q2; u8 k0, k1, k2, k3; u32 y0, y1; u16 w, h2; u16 v0, v1; };
void f(Tf* t, const Sf* s, u32 o) { t->b = 0; u8 k = fn_00b7798c(s->f & 0x9f); t->a = (s->f & 0x20) ? 1 : 2; t->c = k; t->e = 0; t->h = 0; t->o = o; t->d = 1; t->r = s->r; t->y0 = 0; t->k0 = 2; t->g = 0; t->i = 0; t->k1 = 0; t->w = s->w; s8 q685 = t->y1; q685 = 64; t->z0 = 0; t->q0 = 64; t->z1 = 0; t->z2 = 0; t->q2 = 64; t->q1 = 64; t->h2 = s->h; t->v0 = 0; t->v1 = 0; }
// as ._Z1fP2TfPK2Sfj 00affbfc
