#include "wkc2.h"
struct V4_00a816dc { float x, y, z, w; }; struct Mt_00a816dc { V4_00a816dc r[4]; }; extern "C" { extern int g_01534c10_[]; float fn_00a778a0(float, float); float fn_00a78b30(float); }
float f_00a816dc(const Mt_00a816dc* m, const V4_00a816dc* v, float r, float* o) { const V4_00a816dc *b = &m->r[1], *c = &m->r[2], *d = &m->r[3]; float x = v->x * m->r[0].x + v->y * b->x + v->z * c->x + d->x; float z = v->x * m->r[0].z + v->y * b->z + v->z * c->z + d->z;float a; if (g_01534c10_[0] == 0) a = fn_00a778a0(x, -z) * 0.15915494f; else a = fn_00a778a0(x, z) * 0.15915494f;if (o) { float d; if (r <= 0.0f || !(r * r > (d = x * x + z * z))) *o = 1.0f; else *o = __builtin_sqrtf(d) / r; } return a; }
// as ._Z10f_00a816dcPK11Mt_00a816dcPK11V4_00a816dcfPf 00a816dc
