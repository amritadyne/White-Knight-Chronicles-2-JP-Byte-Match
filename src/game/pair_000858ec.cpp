#include "wkc2.h"
struct Al { virtual void v0(); virtual void v4(); virtual void v8(void*, u32); }; struct B { Al* own; u32 k4; u32 k8; u32 k12; }; struct Nd { Nd* pv; Nd* nx; u32 l, k12; B d; };
struct S { u32 k0; void* hd4; void* k8; u32 k12; u32 a16[4]; u32 k32; u32 k36; int k40; u32 k44; u32 k48; char p[16]; void* k68; u32 l72[4]; char l88[16]; };
struct Str { u32 w[13]; Str(const char*) __asm__("fn_00088658"); ~Str() __asm__("fn_000886a8"); }; struct Thr { u32 w[28]; Thr() __asm__("fn_00bd07bc"); ~Thr() __asm__("fn_00bd12d0"); }; inline void* operator new(unsigned int, void* p) { return p; } extern "C" void op_del(void*, void*) __asm__("fn_00bc39d0"); inline void operator delete(void* a, void* b) { op_del(a, b); }
extern "C" u32 fn_00bda8b4(u32, int);
extern "C" static u8 __attribute__((noinline)) stub_00081edc(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_000822c4(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_00082298(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void* __attribute__((noinline)) stub_000820c0(S* p0, u32 p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void* __attribute__((noinline)) stub_00082148(S* p0, u32 p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static Nd* __attribute__((noinline)) stub_000835a8(S* p0, u32 p1, void* p2, Al* p3, bool p4) { Nd* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }
extern "C" static Nd* __attribute__((noinline)) stub_00083b6c(S* p0, u32 p1, void* p2, Al* p3, bool p4) { Nd* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }
extern "C" static void __attribute__((noinline)) stub_00082df0(S* p0, void* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" { void fn_00088658_2(Str*, const char*) __asm__("fn_00088658"); u32 fn_00bdac34(void*, int); u8 fn_00088720(Str*, u32, u32, int); u8 fn_00bd2178(void*, void*); }
struct No { Nd* pv; Nd* nx; u32 l, k12; Str d; No(const char* nm) : d("uskCStack") { pv = 0; nx = 0; l = 0; k12 = 0; fn_00088658_2(&d, nm); } };
extern "C" Str* fn_000858ec(S* s, u32 z, const char* nm, int top) { Str* r = 0; if (stub_00081edc(s)) return r; stub_000822c4(s); u32 h = fn_00bda8b4(68, 15); u32 w = fn_00bda8b4(z, 15); Nd* n; u32 t = h + w; if (top) n = stub_00083b6c(s, t, stub_000820c0(s, t), 0, 0); else n = stub_000835a8(s, t, stub_00082148(s, t), 0, 0); r = 0; if (n) { No* m = new (n) No(nm); r = &m->d;  if (fn_00088720(r, fn_00bdac34((char*)n + 68, 15), w, 0) && fn_00bd2178(s->l72, n)) r->w[11] = (u32)s; else { stub_00082df0(s, n, 1); r = 0; } } stub_00082298(s); return r; }
