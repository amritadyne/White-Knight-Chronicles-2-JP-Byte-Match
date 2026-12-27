#include "wkc2.h"
struct V3 { float x, y, z; };
extern "C" float sqrtf(float);
static inline float ds(const V3* a, const V3* b) { float x = a->x - b->x, y = a->y - b->y, z = a->z - b->z; return __builtin_sqrtf(x * x + y * y + z * z); }
float f(const V3* p, const V3* q, const V3* r, const V3* s, float c) { if (c == 0.0f) return 3.402823466e+38f; float d0 = ds(p, r); V3 a, b; a.x = p->x + q->x; a.y = p->y + q->y; a.z = p->z + q->z; b.x = r->x + s->x; b.y = r->y + s->y; b.z = r->z + s->z; float d1 = ds(&a, &b); return c / (c + d1 - d0); }
// as ._Z1fPK2V3S1_S1_S1_f 00a825d8
