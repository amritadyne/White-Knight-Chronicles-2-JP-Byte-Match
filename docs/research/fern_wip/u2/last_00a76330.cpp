#include "wkc2.h"
struct Bu { void* a; u32 b; }; struct Pk { u32 a; Bu* b; };
extern "C" { int fn_00a771a0(Bu*, u32); int fn_00a77230(Bu*, int, int, int, Bu*); }
int f(Bu* b, Pk* p) { int r = fn_00a771a0(b, 8); if (r == -1) return r; Bu q; q.a = p; q.b = 4; r = fn_00a77230(b, r, 9, 24, &q); if (r == -1) return r; r = fn_00a77230(b, r, 2, 28, p->b); return r; }
// as ._Z1fP2BuP2Pk 00a76330
