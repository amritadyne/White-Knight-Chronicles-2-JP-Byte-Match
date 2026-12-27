#include "wkc2.h"
struct Bu_00a76330 { void* a; u32 b; }; struct Pk_00a76330 { u32 a; Bu_00a76330* b; };
extern "C" { int fn_00a771a0(Bu_00a76330*, u32); int fn_00a77230(Bu_00a76330*, int, int, int, Bu_00a76330*); }
int f_00a76330(Bu_00a76330* b, Pk_00a76330* p) { int r = fn_00a771a0(b, 8); if (r == -1) return r; Bu_00a76330 q; q.a = p; q.b = 4; r = fn_00a77230(b, r, 9, 24, &q); if (r == -1) return r; r = fn_00a77230(b, r, 2, 28, p->b); return r; }
// as ._Z10f_00a76330P11Bu_00a76330P11Pk_00a76330 00a76330
