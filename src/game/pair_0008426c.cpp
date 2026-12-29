#include "wkc2.h"
struct Al { virtual void v0(); virtual void v4(); virtual void v8(void*, u32); }; struct B { Al* own; u32 k4; u32 k8; u32 k12; }; struct Nd { Nd* pv; Nd* nx; u32 l, k12; B d; };
struct Bk { Al* own; u32 k4, k8; u32 r : 29; u32 f : 1; u32 b : 1; u32 a : 1; };
struct S { u32 k0; void* hd4; void* k8; u32 k12; struct I { u32 a16[8]; u32 k32; u32 k36; int k40; u32 k44; u32 k48; } i; void* k68; u32 l72[4]; char l88[16]; };
extern "C" static u8 __attribute__((noinline)) stub_00081edc(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_000822c4(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_00082298(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_00081f14(Al* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static u32 __attribute__((noinline)) stub_00082d50(S* p0, void* p1, int p2) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern "C" static void* __attribute__((noinline)) stub_000835a8(S* p0, u32 p1, void* p2, Al* p3, bool p4) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }
extern "C" static void* __attribute__((noinline)) stub_00083b6c(S* p0, u32 p1, void* p2, Al* p3, bool p4) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }
extern "C" { u32 fn_00bce97c(u32, int) __attribute__((const)); void fn_000886a8(void*); }
extern "C" int fn_0008426c(S* s, void** o, u32* oz) { if (!stub_00081edc(s)) { if (o) *o = 0; if (oz) *oz = 0; return 0; } S::I* i = &s->i; stub_000822c4(s); Bk* b = (Bk*)((char*)s->k68 + 16); u32 fl = i->k48; Al* al = 0; bool f = b->f; if (b->own) { al = b->own; stub_00081f14(al, 0); } u32 e = fn_00bce97c(i->k32, i->k40); u32 st = fn_00bce97c((u32)b, 16); b->own = 0; b->f = 0; u32 z = e - st; stub_00082d50(s, (void*)st, 0); void* r; if (!(i->k48 & 1)) r = stub_000835a8(s, z, s->k68, al, f); else r = stub_00083b6c(s, z, s->k68, al, f); s->k68 = 0; fn_000886a8(i); if (o) *o = r; if (oz) *oz = z; stub_00082298(s); bool v = 0; if (r) v = !((fl >> 1) & 1); return v; }
