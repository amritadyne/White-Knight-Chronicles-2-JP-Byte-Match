#include "wkc2.h"
extern "C" void stub_any();
extern "C" void* fn_00c1b140(void*);
extern "C" void fn_00c1b0a8(void*, void*);
#include "wkc2_ref.h"
struct Nd { u32 key; Ref<2> r; Nd* next; void set(u32 k, const Ref<2>& q) { key = k; r = q; } void sr(const Ref<2>& q) { r = q; } void* operator new(__SIZE_TYPE__, void* p) throw() { return p; } };
struct Al { char a[16]; char f[4]; void* get() { return fn_00c1b140(f); } void put(void* p) { fn_00c1b0a8(f, p); } void del(Nd* n) { n->~Nd(); put(n); } }; Al g_014ef410;
struct A { u32 a; Nd* head; };
struct Np : Nd { void operator delete(void* p) { g_014ef410.put(p); } };
static inline void del(Nd* n) { n->~Nd(); g_014ef410.put(n); }
extern "C" void fn_002d3774(A* t, u32 k) { Nd* q = 0; for (Nd* n = t->head; n; q = n, n = n->next) { if (n->key == k) { g_014ef410.del(n); if (q) q->next = n->next; else t->head = n->next; return; }  } }
