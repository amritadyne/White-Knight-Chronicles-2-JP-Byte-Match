extern "C" void stub_any();
#include "wkc2.h"
struct E_00acbcdc { u32 id; u32 z[132]; };
struct A_00acbcdc { u32 z[535]; E_00acbcdc* b; u32 q; int n; int cnt() const { return n; } E_00acbcdc& operator[](u32 i) { if (i >= (u32)n) i = 0; return b[i]; }  };
struct T_00acbcdc { u32 z[38]; u32 rw[6]; A_00acbcdc a; };
extern "C" void fn_00adecdc(void*);
extern "C" void fn_00adec30(void*);
int f_00acbcdc(T_00acbcdc* t, int i) { if (i < 0) i = 0; fn_00adecdc(t->rw); int r = -1; if (i >= t->a.cnt()) i = t->a.cnt() - 1; if (i >= 0) r = t->a[i].id; fn_00adec30(t->rw); return r; }
// as ._Z10f_00acbcdcP10T_00acbcdci 00acbcdc
