#include "wkc2.h"
struct S { S() {} char p[396]; void* a; u32 b; int c; float d; float v; int g, h; float y, w; u8 f; }; extern "C" int fn_00bc5790(void*, void*);
extern "C" void fn_001576c8(S* s, void* a, u32 b, float x, float y, float v, u8 f, float w) { if (0 != a) { s->a = a; s->b = b; s->c = 0; s->d = x; s->y = y; s->h = 0; s->g = 0; s->w = w; s->v = 100.0f <= v ? 99.0f : v / (100.0f - v); s->f = f; fn_00bc5790(s->a, (void*)b);} }
