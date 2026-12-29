#include "wkc2.h"
struct K76; struct EE { char p[76]; K76* k76; char p2[180]; struct K260* k260; struct K264* k264; char p3[28]; u32 k296; }; struct E8 { char p[8]; EE* k8; }; struct W1 { char p[108]; E8* k108; }; extern W1* g_014a54b8;
struct It { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void* v4();  };
struct S { u32 n() const { return h22; } char p[22]; u16 h22; u32 z[2]; u32 k32; }; struct X { char p[8]; u8 b8; }; extern bool g_0152df47[];
extern "C" It* fn_003e447c(S*, u16);
extern "C" X* fn_003ea758(It*);
extern "C" u8 fn_003e79f4(S*, int, int, int, int, void**, u32*, int);
extern "C" static void __attribute__((noinline)) stub_00417ef8(void* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" bool fn_0041a644(S* s) { if (!g_0152df47[0] || !g_014a54b8->k108 || !g_014a54b8->k108->k8 || !g_014a54b8->k108->k8->k296 || !s) return false; if (s->k32 != 3) { for (u16 i = 0; i < s->n(); i++) { It* e = fn_003e447c(s, i); if (!e) continue; X* x = fn_003ea758(e); if (!x) continue; u8 t = x->b8; if (t == 16 || t == 17 || t == 32 || t == 48) stub_00417ef8(e->v4()); } } else { for (u16 i = 0; i < s->n(); i++) { void* a = 0; u32 b = 0; if (fn_003e79f4(s, 32, 0, 0, i, &a, &b, 0)) stub_00417ef8(a); } } return true; }
