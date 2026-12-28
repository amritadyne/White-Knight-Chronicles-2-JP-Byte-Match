// flags: -O2
#include "wkc2.h"
struct V4 { float x, y, z, w; };
static inline void cp(V4* d, const V4* s) { d->x = s->x; d->y = s->y; d->z = s->z; d->w = s->w; }
static inline bool eq(const V4* a, const V4* b) { return a->x == b->x && a->y == b->y && a->z == b->z; }
static inline void c3(V4* d, const V4* s, const float* y, const float* z) { d->x = s->x; d->y = *y; d->z = *z; d->w = s->w; }
void f(const V4* p, const V4* a, const V4* b, V4* o) { unsigned long long h__ = (u32)b; const float *ay = &a->y, *az = &a->z, *by = &((const V4*)(u32)h__)->y, *bz = &b->z; if (a->x == b->x && *ay == *by && *az == *bz) { c3(o, a, ay, az); return; } float dx = b->x - a->x, dy = *by - *ay, dz = *bz - *az; float t = ((p->x - a->x) * dx + (p->y - *ay) * dy + (p->z - *az) * dz) / (dx * dx + dy * dy + dz * dz); if (t < 0.0f) { c3(o, a, ay, az); return; } if (t > 1.0f) { c3(o, b, by, bz); return; } o->x = a->x + dx * t; o->y = *ay + dy * t; o->z = *az + dz * t; o->w = 1.0f; }
// as ._Z1fPK2V4S1_S1_PS_ 00a81860
