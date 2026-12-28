#include "wkc2.h"
enum Y1 { NO, YES }; struct S { char p[2324]; short c, n; u32 z; float a, b, r; };
extern "C" {
extern "C" Y1 fn_005dac30(S* s, float t) { short id = s->n; if (id == -1) return NO; float d = 1.0f / (t * s->r); u32 f = 0; s->a -= d; if (s->a <= 0.0f) { s->a = 0.0f; f |= 1; } s->b += d; if (s->b >= 1.0f) { s->b = 1.0f; f |= 2; } if ((f & 1) && (f & 2)) { s->a = 1.0f; s->n = -1; s->c = id; s->b = 0.0f; } return YES; }
}
