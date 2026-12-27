#include "wkc2.h"
struct E { u32 k; void* p; }; extern const E ta[]; extern "C" void fn_00bc60d0(void*, u32, void*);
extern "C" void fn_0027712c(void* s) { if (s) for (const E* e = ta; e->p; e++) fn_00bc60d0(s, e->k, e->p); }
