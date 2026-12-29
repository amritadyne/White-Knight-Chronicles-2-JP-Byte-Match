#include "wkc2.h"
struct A0 { u16 v, k; }; struct A1 { u32 v; u16 k; }; struct A2 { u32 v, k; }; struct A3 { u32 v; u64 k; }; struct T { void* p; u16 ty, n; };
template <class A, class K> inline A* fd(const T* t, K k) { A* p = (A*)t->p; for (u32 i = 0; i < t->n; i++, p++) if (p->k == k) return p; return 0; }
extern "C" u32 fn_00077678(T* t, u32 k, u32 d) { switch (t->ty) { case 0: { A0* p = fd<A0>(t, k); if (p) d = p->v; break; } case 1: { A1* p = fd<A1>(t, k); if (p) d = p->v; break; } case 2: { A2* p = fd<A2>(t, k); if (p) d = p->v; break; } case 3: { A3* p = fd<A3>(t, k); if (p) d = p->v; break; } } return d; }
