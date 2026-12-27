#include "wkc2.h"
extern "C" struct E { char p[60]; }; struct S { char p[24860]; E e[12]; }; extern "C" void* fn_000194e4(S* s, u32 i) { return i < 12 ? &s->e[i] : 0; }
