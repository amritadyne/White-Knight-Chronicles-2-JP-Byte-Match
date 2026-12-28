#include "wkc2.h"
extern "C" struct V { short a, b, c; }; struct R { V v; char q[458]; }; struct B { char p[29840]; R a[64]; }; extern "C" { void fn_005782a4(B** s, int i, float* v) { V* h = &((B*)(i * 464 + (u32)*s))->a[0].v; h->a = (short)(v[0] * 10.0f); h->b = (short)(v[1] * 10.0f); h->c = (short)(v[2] * 10.0f); } }
