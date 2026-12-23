extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b34268> struct Ar_00b34268 { T_00b34268* d; int n; int cap; T_00b34268& operator[](int i) { return d[i]; } };
extern "C" { int fn_0105af08(void*, u64); int fn_0105afa8(void*, u64); int fn_0105af28(void*); void fn_00bcc1d0(const char*, int); }
struct E_00b34268 { void* p; int z; u8 b; };
extern char stub_K1[];
extern char stub_K2[];
extern char stub_K3[];
struct T_00b34268 { u32 a; int z; E_00b34268* e; int w; int y[2]; int h; int tl; int l1[6]; int l2[6]; int cv[2]; int cw[2]; u32 full; void* gt(int k, int* o) { E_00b34268& e = this->e[k]; E_00b34268& g = this->e[tl]; *o = w; void* q = e.p; g.b = 0; return q; } };
extern "C" void* fn_00b34268(T_00b34268* t, int* o, int* ix) { int r = fn_0105af08(t->l2, 0); if (r) fn_00bcc1d0(stub_K1, r); while (t->full >= t->a - 2) { r = fn_0105afa8(t->cw, 0); if (r) fn_00bcc1d0(stub_K2, r); } r = fn_0105af28(t->l2); if (r) fn_00bcc1d0(stub_K3, r); void* p = 0; *o = 0; fn_0105af08(t->l1, 0); int k = t->tl; int n = (k + 1) % t->a; if (n != t->h) { E_00b34268& e = t->e[k]; *ix = k; E_00b34268& g = t->e[t->tl]; *o = t->w; p = e.p; g.b = 0;} fn_0105af28(t->l1); return p; }
// as .fn_00b34268 00b34268
