extern "C" void stub_any();
#include "wkc2.h"
struct E_00acaedc { u32 id; u32 z[132]; };
struct A_00acaedc { u32 z[535]; E_00acaedc* b; u32 q; u32 n; const E_00acaedc& operator[](u32 i) const { if (i >= (u32)n) i = 0; return b[i]; } int cnt() const { return n; } };
struct T_00acaedc { u32 z[44]; A_00acaedc a; };
int f_00acaedc(T_00acaedc* t, u32 id) { const A_00acaedc& a = t->a; for (int i = 0; i < a.cnt(); i++) if (a[i].id == id) return i; return -1; }
// as ._Z10f_00acaedcP10T_00acaedcj 00acaedc
