#include "wkc2.h"
struct E { int k, v; }; struct S { char z[12]; E* e; u16 z1, n; int f; }; 
struct Ptr;
typedef u32 Q;
struct Ptr { E* p; operator E*() const { return p; } };
extern "C" Q fn_0045d548(S* s, u32 k) {
Ptr r; r.p = 0; __typeof__(s->f) x_0 = s->f; if (x_0 < 0) for (u16 i = 0; i < s->n; i++) if (s->e[i].k == k) { r.p = &s->e[i]; return *(Q*)&r; } return *(Q*)&r;}
