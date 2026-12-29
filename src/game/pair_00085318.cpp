#include "wkc2.h"
struct Li; struct Nd { Nd* pv; Nd* nx; Li* l; u32 k12; u32 k16[7]; u32 k44; u32 k48; u32 k52, k56, k60; void clr() { pv = 0; nx = 0; l = 0; k12 = 0; } }; struct Li { u32 k0; Nd* hd; Nd* tl; u16 cnt; u16 pw; void rem(Nd* x) { if (hd == x) hd = x->nx; if (tl == x) tl = x->pv; if (x->pv) x->pv->nx = x->nx; if (x->nx) x->nx->pv = x->pv; x->pv = 0; x->nx = 0; x->l = 0; x->k12 = 0; --cnt; pw = 1; while (cnt > pw) pw <<= 1; for (Nd* n = hd; n; n = n->nx) ; } };
struct S { u32 k0; Nd* hd4; Nd* k8; u32 k12; u32 a16[8]; u32 k48; char p[16]; Nd* k68; Li l72; Li l88; };
extern "C" static u8 __attribute__((noinline)) stub_00081edc(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_000822c4(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_00082298(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static Nd* __attribute__((noinline)) stub_00081e84(S* p0) { Nd* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static Nd* __attribute__((noinline)) stub_00082040(S* p0, u32 p1) { Nd* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static Nd* __attribute__((noinline)) stub_000835a8(S* p0, u32 p1, Nd* p2, u32 p3, u8 p4) { Nd* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }
extern "C" static Nd* __attribute__((noinline)) stub_00083b6c(S* p0, u32 p1, Nd* p2, u32 p3, u8 p4) { Nd* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }
extern "C" static u32 __attribute__((noinline)) stub_00081ef8(S* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
struct B { u32 z; u32 k4; }; extern "C" { u32 fn_00bce97c(void*, int); void fn_00088720(void*, u32, u32, int); }
extern "C" u32 fn_00085318(S* s, u32 a, u8 b, int top, u32 id) { if (stub_00081edc(s)) return 0; stub_000822c4(s); Nd* n; if (!id) n = stub_00081e84(s); else n = stub_00082040(s, id); if (__builtin_expect(n != 0, 1)) { B* q = (B*)n->k16; u32 z = q->k4; if (z) { u32 e = fn_00bce97c(q, 16); if (!top) { if (!stub_000835a8(s, z, n, a, b)) goto no; fn_00088720(s->a16, e, q->k4, 0); s->k68 = n; } else { if (!stub_00083b6c(s, z, n, a, b)) goto no; fn_00088720(s->a16, e, q->k4, 1); s->k68 = n; } stub_00082298(s); if (!e) return 0; return stub_00081ef8(s); } } no: stub_00082298(s); return 0; }
