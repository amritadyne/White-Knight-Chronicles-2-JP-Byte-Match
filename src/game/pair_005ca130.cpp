#include "wkc2.h"
struct P { virtual ~P(); int z; }; struct S { P* p; }; extern "C" void fn_00bc6610(void*, void*, void*); extern "C" void* fn_00096b70(); 
extern "C" void fn_005ca130(S* s) { if (s->p) { char l[16]; fn_00bc6610(l, fn_00096b70(), s->p); if (s->p) delete s->p; s->p = 0; } }
