#include "wkc2.h"
extern "C" bool fn_0004ff0c(void*, u32, u32); struct T { char p[404]; u32 k; };
extern "C" int fn_0066012c(void* a, void* z, T* t) { if (!t) return 1; bool b = fn_0004ff0c(t, t->k, 836); int r = 5; if (b) r = 4; return r; }
