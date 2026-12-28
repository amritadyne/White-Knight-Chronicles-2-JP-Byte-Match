#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[476]; u32 a476; char z480[4244]; u32 a4724; char z4728[72]; u32 a4800; };
 
extern "C" {


extern "C" u32 fn_008ee1e0(S* s) { if (s->a476 != 0) { if (s->a476 != 1) { if (s->a476 != 3) { if (s->a476 == 2) { s->a4800 = 3; if (s->a4724 == 1) { s->a4800 = s->a476; } } goto done_; } s->a4800 = 4; goto done_; } } s->a4800 = s->a476; done_: return s->a4800; }
}
