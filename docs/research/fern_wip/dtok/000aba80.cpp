#include "wkc2_ref.h"

extern "C" { void* fn_00bc3b50(void* mem, int n, int cls); void fn_00bc3c50(void* mem, void* p, int n, int cls); }
struct tlsr { void* f_0; };
extern __thread tlsr tls_00bdd1b0_0;
struct Hk { int v; u16 sz; };
struct Q { int v; u16 sz; Q(void*) __asm__("fn_00bc42d0"); char w[232]; void* operator new(__SIZE_TYPE__ n) { Hk* h = (Hk*)fn_00bc3b50(tls_00bdd1b0_0.f_0, n, 61); h->sz = n; return h; } void operator delete(void* p) { fn_00bc3c50(tls_00bdd1b0_0.f_0, p, ((Hk*)p)->sz, 61); } };
struct T { char p[20]; int n; char q[28]; Q* a[10]; };
extern "C" void fn_000aba80(T* t, void* o) { int n = t->n; if (n > 9) return; Q* q = new Q(o); t->a[n] = q; t->n++; }
// as .fn_000aba80 000aba80
