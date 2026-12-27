#include "wkc2.h"
struct V { int a, b, c; }; struct S { char p0[332]; void* p; }; extern "C" V fn_00bc8a30(int); extern "C" void* fn_00bc9490(V, int, int); 
extern "C" void fn_00879740(S* s) { if (!s->p) { V v = fn_00bc8a30(16); s->p = fn_00bc9490(v, 28672, 0); } }
