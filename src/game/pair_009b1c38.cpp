#include "wkc2.h"
extern "C" struct E { u8 b : 1, c : 7; }; struct S { char p[17]; union { E e[4]; struct { u8 x; } f[4]; }; }; extern "C" bool fn_009b1c38(S* s, int i) { return s->e[i].b; }
