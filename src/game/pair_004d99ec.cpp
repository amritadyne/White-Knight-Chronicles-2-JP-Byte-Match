#include "wkc2.h"
struct R { float a, b, c, d; }; struct M { char p[32]; float a, b; int z; float c; int y; float d; }; static inline void one(float& r, const M* m) { r = 0.0f; float d = m->a - m->b; if (d * d >= 0.0001f) r = (m->c - m->d) / d; } static inline void two(float& r, const M* m) { r = 0.0f; float d = m->b - m->a; if (d * d >= 0.0001f) r = (m->b * m->c - m->a * m->d) / d; }
extern "C" void fn_004d99ec(R* r, const M* m) { one(r->a, m); two(r->b, m); r->c = m->c; r->d = m->d; }
