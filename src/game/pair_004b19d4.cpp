#include "wkc2.h"
extern "C" struct S { char q[28]; u16 n; void* p; }; extern "C" void* fn_004b19d4(S* s) { if (!s->p) return 0; return s->n ? s->p : 0; }
