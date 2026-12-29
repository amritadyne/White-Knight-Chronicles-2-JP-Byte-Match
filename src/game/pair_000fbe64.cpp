#include "wkc2.h"

struct Q { u32 a; u16 b, c; u32 d, e; u8 t; }; struct St { int k0; u16 h4, h6; int k8; float f12; int k16; }; struct Rq { u32 a; u16 b, c; u32 d, e; u8 t; Rq() { __builtin_memset(this, 0, 16); } }; struct Rp { u32 a; u16 b, c; u32 d, e; u8 t; char p[3]; };
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) St* stub_000f9420(void* a0, int a1) { St* r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) u8 stub_000faf54(void* a0, void* a1) { u8 r; fn_00bc3c80(0); __asm__ __volatile__("" : "=r"(r) : "r"(a0), "r"(a1)); return r; }
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); }
static inline bool has(void* s, int k) { return stub_000f9420(s, k) != 0; } 
 static inline bool add(void* s, Q* q) { return stub_000faf54(s, q) != 0; }  static inline bool no(void* s, int k) { return stub_000f9420(s, k) == 0; } static inline bool ok(void* a) { return a != 0; } static inline bool bad(void* s, int k, void* a) { return !a || stub_000f9420(s, k) != 0; } static inline bool nad(void* s, Q* q) { return !stub_000faf54(s, q); } static inline bool add2(void* s, Q* q) { if (!stub_000faf54(s, q)) return false; return true; } struct S { char p[718088]; char a[21040]; char b[21040 - 0]; char q[760168 - 760168]; }; struct S2 { char p[760168]; u16 d, c; u32 e; }; char ck1[__builtin_offsetof(S, b) == 720896 + 18232 ? 1 : -1];
extern "C" int fn_000fbe64(S* s, u32* a) { if (!a || stub_000f9420(s, 16)) return 0; Q q; ((S2*)s)->e = *a; q.c = 0; q.t = 16; if (!stub_000faf54(s, &q)) return 0; fn_00bc2f30(s->a, 0, 21040); fn_00bc2f30(s->b, 0, 21040); ((S2*)s)->d = 0; ((S2*)s)->c = 0; return 1; }