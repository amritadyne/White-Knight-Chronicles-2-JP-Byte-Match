#include "wkc2.h"
extern "C" void stub_any();
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Al_00acbd88 { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); }; struct SG_00acbd88 { u32 z[2]; Al_00acbd88* al; }; extern SG_00acbd88 sg __asm__("lbl_0141c5d8");
struct B_00acbd88 { u32 cap; u32 sz; u32 z; B_00acbd88* nx; B_00acbd88* pv; u32 dat[4]; };
struct R_00acbd88 { Al_00acbd88* al; B_00acbd88* hd; u32 tag; u32 cap; u32 used; B_00acbd88 b0;
void fr(B_00acbd88* b, B_00acbd88* p) { cap -= b->cap; p->pv = 0; al->v1(b, tag, 0, 0); hd = p; }
void shrink(u32) { u32 n = used; if (unlikely(n == 0)) return; B_00acbd88* b = hd; while (b != 0 && n != 0) { B_00acbd88* p = b->nx; u32 s = b->sz; u32 u = used; if (likely(s > n)) { used = u - n; b->sz -= n; n = 0; } else { used = u - s; n -= s; b->sz = 0; if (b != &b0) { p->pv = 0; cap -= b->cap; al->v1(b, tag, 0, 0); hd = p; } } b = p; } } };
struct E_00acbd88 { int id; u32 st; u32 z[131]; };
struct A_00acbd88 { Al_00acbd88* al; u32 tag; E_00acbd88* inl; u32 z[532]; E_00acbd88* b; u32 c; u32 n; void clear() { n = 0; if (inl != b) al->v1(b, tag, 0, 0); } E_00acbd88& operator[](u32 i) { if (!(i < n)) i = 0; return b[i]; } };
extern "C" void fn_00ae2514(void*);
extern "C" void fn_00ae04ec(void*);
struct T_00acbd88;
extern "C" void fn_00ac93f0(T_00acbd88*);
extern "C" void fn_00ab6ca0(void*, u32, int);
struct T_00acbd88 { virtual ~T_00acbd88(); void* p[37]; u32 rw[6]; A_00acbd88 a; u8 f1; u32 z2[63]; R_00acbd88 r; u32 q[6]; };
T_00acbd88::~T_00acbd88() { fn_00ae2514(q); r.shrink(r.used); a.clear(); fn_00ae04ec(rw); fn_00ac93f0(this); }
// as ._ZN10T_00acbd88D1Ev 00acbd88
// as ._ZN10T_00acbd88D2Ev 00acecb0
