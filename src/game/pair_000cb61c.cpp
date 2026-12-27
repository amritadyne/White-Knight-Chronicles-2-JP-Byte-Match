#include "wkc2.h"
struct H { void* h; void a(const void* v); }; extern "C" { void fn_00bc48f0(void*, const void*); void fn_00bc4900(void*, const void*); struct A { char p[96]; char q[64]; char r[124]; void* h; };
extern "C" void fn_000cb61c(A* a) { void** h = &a->h; const char* q = a->q; fn_00bc48f0(*h, a->r - 0); fn_00bc4900(*h, q); } }
