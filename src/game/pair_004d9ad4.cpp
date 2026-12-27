#include "wkc2.h"
struct R { float a, b, c, d; }; struct M { char p[92]; float d, a; int z; float c; int y; float e, f; }; static inline void one(float& r, const M* m) { r = 0.0f; float d = -m->a; if (d * d >= 0.0001f) r = (m->c - m->e) / d; } static inline void two(float& r, const M* m) { r = 0.0f; float d = m->a; if (d * d >= 0.0001f) r = (d * m->c) / d; }
extern "C" void fn_004d9ad4(R* r, const M* m) { one(r->a, m); two(r->b, m); r->c = m->d; r->d = m->f; }
