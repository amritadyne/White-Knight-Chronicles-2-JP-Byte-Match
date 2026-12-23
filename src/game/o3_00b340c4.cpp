extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b340c4> struct Ar_00b340c4 { T_00b340c4* d; int n; int cap; T_00b340c4& operator[](int i) { return d[i]; } };
extern "C" { int fn_0105af08(void*, u64); int fn_0105afa8(void*, u64); int fn_0105af28(void*); void fn_00bcc1d0(const char*, int); }
struct E_00b340c4 { void* p; int z; u8 b; };
extern char stub_K1[];
extern char stub_K2[];
extern char stub_K3[];
struct T_00b340c4 { u32 a; int z; E_00b340c4* e; int w; int y[2]; int h; int tl; int l1[6]; int l2[6]; int cv[4]; int full; void* get(int n, int* o, u8* b, int* ix) { E_00b340c4& x = e[n]; *ix = n; *o = w; *b = x.b; x.b = 0; return x.p; } };
extern "C" void* fn_00b340c4(T_00b340c4* t, int* o, u8* b, int* ix) { int r = fn_0105af08(t->l2, 0); if (r) fn_00bcc1d0(stub_K1, r); while (t->full == 0) { r = fn_0105afa8(t->cv, 0); if (r) fn_00bcc1d0(stub_K2, r); } r = fn_0105af28(t->l2); if (r) fn_00bcc1d0(stub_K3, r); void* p = 0; fn_0105af08(t->l1, 0); *o = 0; int n = (t->h + 1) % t->a; if (t->tl != n) { E_00b340c4* e = &t->e[n]; *ix = n; *o = t->w; void* q = e->p; *b = e->b; e->b = 0; p = q; } fn_0105af28(t->l1); return p; }
// as .fn_00b340c4 00b340c4
