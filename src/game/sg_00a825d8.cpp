#include "wkc2.h"
struct V3_00a825d8 { float x, y, z; };
extern "C" float sqrtf(float);
static inline float ds(const V3_00a825d8* a, const V3_00a825d8* b) { float x = a->x - b->x, y = a->y - b->y, z = a->z - b->z; return __builtin_sqrtf(x * x + y * y + z * z); }
float f_00a825d8(const V3_00a825d8* p, const V3_00a825d8* q, const V3_00a825d8* r, const V3_00a825d8* s, float c) { if (c == 0.0f) return 3.402823466e+38f; float d0 = ds(p, r); V3_00a825d8 a, b; a.x = p->x + q->x; a.y = p->y + q->y; a.z = p->z + q->z; b.x = r->x + s->x; b.y = r->y + s->y; b.z = r->z + s->z; float d1 = ds(&a, &b); return c / (c + d1 - d0); }
// as ._Z10f_00a825d8PK11V3_00a825d8S1_S1_S1_f 00a825d8
