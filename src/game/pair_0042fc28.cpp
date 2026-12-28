#include "wkc2.h"
extern "C" struct S { char p[68]; void* t; }; extern "C" { const char** fn_00033138(void*, int, int); const char* fn_0042fc28(S* s, int a) { const char** p = fn_00033138(s->t, a, 1); if (!p) return 0; return *p ? *p : ""; } }
