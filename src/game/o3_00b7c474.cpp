extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6c998(void*, u32); void* fn_00c6b7a8(void*); }
extern char co[] __asm__("lbl_01552ac0");
#define ASS(e, fl, ln) fn_00c61740(fn_00c6d290(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(co, "************Debug assertion Failure************\n"), "Equation [ "), e " ]\n"), "File [ "), fl), " ]\n"), "Line [ "), ln), " ]\n")
extern bool dbg __asm__("lbl_01432791");
struct It_00b7c474 { u32 v, i; }; struct Tb_00b7c474 { u32 z; char (*a)[16]; u32 n; inline void* at(u32 i) { if (!(i < n)) { ASS("index < m_RegisterNum", "../mxlib/mxlib/mx_fpconstregister.h", 33); while (dbg) {} } return a[i]; } };
struct D_00b7c474 { u32 z0[2]; u32 w8; u32 z12; u32 w16; u32 z20[5]; struct Vc_00b7c474 { u32 z40; It_00b7c474* b; It_00b7c474* e; inline It_00b7c474* begin() { return b; } inline It_00b7c474* end() { return e; } } v; }; struct A_00b7c474 { u32 z[30]; Tb_00b7c474* t; }; struct B_00b7c474 { u32 z[5]; void* p; };
extern "C" void fn_00bce130(void*, u32, u32, u32, void*);
void f_00b7c474(A_00b7c474* a, B_00b7c474* b, D_00b7c474* d) { for (It_00b7c474 *p = d->v.begin(), *e = d->v.end(); p != e; ++p) { u32 i = p->i; u32 v = p->v; void* q = a->t->at(i); fn_00bce130(b->p, d->w8, v, d->w16, q); } }
// as ._Z10f_00b7c474P10A_00b7c474P10B_00b7c474P10D_00b7c474 00b7c474
