#include "wkc2.h"
extern "C" struct T { char p[24]; union { u16 h; struct { u16 a : 14, b : 1, c : 1; }; }; }; extern "C" int fn_000f390c(void*, T* t, int v) { int r = 0; if (t) { u16 h = t->h; if (v) t->b = 0; r = (h >> 1) & 1; } return r; }
