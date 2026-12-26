#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {}  };
extern "C" { void fn_0002b8ec(K, void*, u32); }
inline void F1(K& k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
inline void F2(const K& k, void*& p, u32 n) { F1((K&)k, p, n); }
struct V { void* p; u16 n; K k; 
bool ok() { return p != 0 && n != 0; }
void Free() { if (ok()) { K t = k; F2(t, p, n * 32); } }
void Reset() { p = 0; n = 0; k = K(2); } };
struct A { int a, b; V* v; };
extern "C" void fn_004200ac(A* a) { if (a->v && a->v->p && a->v->n) { F2(a->v->k, a->v->p, a->v->n * 32); a->v->Reset(); } }
