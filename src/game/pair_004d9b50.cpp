#include "wkc2.h"
#define INF __builtin_inff()
struct O { float a, b, c, d; }; struct S { char p[96]; float x, y, a, b, c; };
extern "C" void fn_004d9b50(O* o, const S* s) { o->a = s->a; o->b = s->b; o->c = s->c; if (s->x * s->x >= 0.0001f) o->d = s->y / s->x; else o->d = INF; }
