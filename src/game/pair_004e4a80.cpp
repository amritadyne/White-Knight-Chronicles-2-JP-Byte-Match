#include "wkc2.h"
struct T { char q[64]; void* p; char r[72]; u8 b; }; struct G { char p[112]; T t; }; extern G* g_004e4a80_0; extern "C" void fn_006a86bc(void*);
extern "C" int fn_004e4a80() { T* t = &g_004e4a80_0->t; fn_006a86bc(t->p); t->b = 1; return 1; }
