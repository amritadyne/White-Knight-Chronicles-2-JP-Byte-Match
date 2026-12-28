#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; };   
struct unk_00129508_l { u32 f_0; }; 
extern "C" {
int fn_01058768(void*);

extern "C" int fn_00129508(S* s) { int t0; unk_00129508_l l;  int r_ = 2;  l.f_0 = 0; t0 = fn_01058768(&l); if (t0 == 0) { if (l.f_0 != 3) { if (l.f_0 == 0) { } else { goto out_; } } else { { r_ = 0; goto out_; } } } r_ = 1; out_: return r_;  }
}
