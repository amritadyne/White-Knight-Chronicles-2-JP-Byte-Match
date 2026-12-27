#include "wkc2.h"
struct V4 { float x, y, z, w; }; struct Mt { V4 r[4]; }; extern "C" { extern int g_01534c10_[]; float fn_00a778a0(float, float); float fn_00a78b30(float); }
float f(const Mt* m, const V4* v, float r, float* o) { float x = v->x * m->r[0].x + v->y * m->r[1].x + v->z * m->r[2].x + m->r[3].x; float z = v->x * m->r[0].z + v->y * m->r[1].z + v->z * m->r[2].z + m->r[3].z;float a; if (g_01534c10_[0] == 0) a = fn_00a778a0(x, -z) * 0.15915494f; else a = fn_00a778a0(x, z) * 0.15915494f;if (o) { float d = x * x + z * z; if (r <= 0.0f || !(r * r > d)) *o = 1.0f; else *o = __builtin_sqrtf(d) / r; } return a; }
// as ._Z1fPK2MtPK2V4fPf 00a816dc
