#include "wkc2.h"
struct V4 { float x, y, z, w; }; struct Mt { V4 r[4]; }; extern "C" { extern int g_01534c10_[]; float fn_00a778a0(float, float); float fn_00a78b30(float); }
float f(const Mt* m, const V4* v, float r, float* o) { const V4 *b = &m->r[1], *c = &m->r[2], *d = &m->r[3]; float x = v->x * m->r[0].x + v->y * b->x + v->z * c->x + d->x; float z = v->x * m->r[0].z + v->y * b->z + v->z * c->z + d->z;float a; if (g_01534c10_[0] == 0) a = fn_00a778a0(x, -z) * 0.15915494f; else a = fn_00a778a0(x, z) * 0.15915494f;if (o) { float d; if (r <= 0.0f || !(r * r > (d = x * x + z * z))) *o = 1.0f; else *o = __builtin_sqrtf(d) / r; } return a; }
// as ._Z1fPK2MtPK2V4fPf 00a816dc
