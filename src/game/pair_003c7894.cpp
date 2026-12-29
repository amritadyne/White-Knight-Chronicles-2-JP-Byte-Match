#include "wkc2.h"
struct R { char p[80]; char k80[32]; s64 k112; char q[8]; char k128[16]; union { u64 a; u8 ab[8]; }; }; struct S { char p[156]; u16 k156; };
extern "C" static R* __attribute__((noinline)) stub_003c6e98(S* p0, u16 p1) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static void __attribute__((noinline)) stub_003c73a8(R* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" char* fn_00bc31f0(char*, const char*);
extern "C" void fn_0007ae60(void*, void*, int);
extern "C" u32 fn_00bc2f00(const char*);
extern "C" void fn_01059a48(const char*, u32*, R*, u32*);
extern "C" u64 fn_0007bb20();
extern "C" void fn_0007b904(s64*, s64);
extern "C" void fn_003c7894(S* s, const char* a, void* b, const char* c) { R* r = stub_003c6e98(s, s->k156); if (!r) return; stub_003c73a8(r); fn_00bc31f0(r->k80, a); fn_0007ae60(r->k128, b, 32); if (c) { u32 n = fn_00bc2f00(c) + 1; u32 m = 80; fn_01059a48(c, &n, r, &m); } r->k112 = fn_0007bb20(); fn_0007b904(&r->k112, -604800); r->a = (r->a & 0x1FFFFFFFFFFFFFFFull) | (1ull << 60); s->k156++; }
