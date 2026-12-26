extern "C" void stub_any();
#include "wkc2.h"
struct E { u32 id; u32 z[132]; };
struct A { u32 z[535]; E* b; u32 q; u32 n; const E& operator[](u32 i) const { if (i >= (u32)n) i = 0; return b[i]; } int cnt() const { return n; } };
struct T { u32 z[44]; A a; };
int f(T* t, u32 id) { const A& a = t->a; for (int i = 0; i < a.cnt(); i++) if (a[i].id == id) return i; return -1; }
// as ._Z1fP1Tj 00acaedc
