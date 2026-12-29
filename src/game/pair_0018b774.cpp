#include "wkc2.h"
struct D { int k; u32 z[3]; void fix(int b) { if (k != -1) k = (int)((char*)k + b); else k = 0; } }; struct S { char p[44]; D d[7]; inline void go(); }; extern "C" { int fn_00082624(void*); void fn_00081f38(void*); }
inline int gb(void* p) { return fn_00082624(p); } inline void en(void* p) { fn_00081f38(p); }
extern "C" void fn_0018b774(S* s) { void* p = s; int b = gb(p); s->d[6].fix(b); s->d[5].fix(b); s->d[4].fix(b); s->d[3].fix(b); s->d[2].fix(b); s->d[1].fix(b); s->d[0].fix(b); en(p); }
