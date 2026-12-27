#include "wkc2.h"
struct E { float x, y, z; }; struct S { char p[4740]; E e[30]; };
extern "C" void fn_005eb854(S* s, float x, float y, float x1, float y1) { float dx = (x1 - x) / 30.0f; float dy = (y1 - y) / 30.0f; for (int i = 0; i < 30; i++) { s->e[i].x = x + dx * i; s->e[i].y = y + dy * i; s->e[i].z = 1.5f; } }
