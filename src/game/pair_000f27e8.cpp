#include "wkc2.h"
#include "wkc2_vmath.h"
struct Nd { Nd* l; Nd* p; Nd* r; u32 k; int v; u8 c; bool nil; }; struct Itr { Nd* p; bool operator==(const Itr& o) const { return p == o.p; } }; struct Tr { int al; Nd* h; int n; }; extern "C" Itr fn_00be3954(Tr*, Itr);
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
inline Nd*& R_(Nd* p) { return p->r; } inline Nd*& L_(Nd* p) { return p->l; } inline Nd*& P_(Nd* p) { return p->p; } inline bool& N_(Nd* p) { return p->nil; } inline const u32& K_(Nd* p) { return p->k; } struct Ls { bool operator()(const u32& a, const u32& b) const { return a < b; } };
struct T2 : Tr { Nd* root() const { return P_(h); } Itr end() { Itr r; r.p = h; return r; } Itr lb(const u32& k) { Itr r; r.p = lb0(k); return r; } Nd* lb0(const u32& k) { Nd* x = root(); Nd* y = h; while (!N_(x)) if (Ls()(K_(x), k)) x = R_(x); else { y = x; x = L_(x); } return y; } }; struct A { int a, b; T2 t; };
extern "C" void fn_000f27e8(A* a, u32 k) { T2* t = &a->t; Itr e = t->lb(k); Itr n = t->end(); if (n == e || k < e.p->k) return; fn_00be3954(t, e); }
