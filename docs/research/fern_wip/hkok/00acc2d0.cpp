extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct T; struct Vt {  virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void open(void*); };
struct Md { u32 ty; u32 ow; u32 z[2]; u32 a; u32 id; }; struct Op { u32 z[9]; Md* m; }; struct T { u32 z[16]; Vt* n; };
extern "C" { static __attribute__((noinline)) void fn_00acb11c(T* a0, Op* a1, void* a2, int a3, void* a4) { __asm__ volatile("" : : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4) : "memory"); stub_any(); } }
extern "C" { static __attribute__((noinline)) void fn_00acbf3c(T* a0, Op* a1, void* a2, int a3, void* a4) { __asm__ volatile("" : : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4) : "memory"); stub_any(); } }
struct T_tw : T {};
struct Op_tw : Op {};
void f(T* t, Op* o, void* a, void* b, void* c) { T_tw* q = (T_tw*)t; Op_tw* r = (Op_tw*)o; if (a) fn_00acb11c(t, o, a, 0, c); else if (b || (u32)c != 0) fn_00acbf3c(t, o, b, 0, c); else { Md* m = o->m; if (unlikely(m->ty == 16) && likely(m->a == 0) && m->id == (u32)q) { m->ow = 0; } else { if (likely(q->n != 0)) q->n->open(o); } } }
// as ._Z1fP1TP2OpPvS3_S3_ 00acc2d0
