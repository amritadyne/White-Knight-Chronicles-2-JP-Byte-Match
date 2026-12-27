extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct T_00acc2d0; struct Vt_00acc2d0 {  virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void open(void*); };
struct Md_00acc2d0 { u32 ty; u32 ow; u32 z[2]; u32 a; u32 id; }; struct Op_00acc2d0 { u32 z[9]; Md_00acc2d0* m; }; struct T_00acc2d0 { u32 z[16]; Vt_00acc2d0* n; };
extern "C" { static __attribute__((noinline)) void stub_fn_00acb11c(T_00acc2d0* a0, Op_00acc2d0* a1, void* a2, int a3, void* a4) { __asm__ volatile("" : : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4) : "memory"); stub_any(); } }
extern "C" { static __attribute__((noinline)) void stub_fn_00acbf3c(T_00acc2d0* a0, Op_00acc2d0* a1, void* a2, int a3, void* a4) { __asm__ volatile("" : : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4) : "memory"); stub_any(); } }
struct T_tw_00acc2d0 : T_00acc2d0 {};
struct Op_tw_00acc2d0 : Op_00acc2d0 {};
void f_00acc2d0(T_00acc2d0* t, Op_00acc2d0* o, void* a, void* b, void* c) { T_tw_00acc2d0* q = (T_tw_00acc2d0*)t; Op_tw_00acc2d0* r = (Op_tw_00acc2d0*)o; if (a) stub_fn_00acb11c(t, o, a, 0, c); else if (b || (u32)c != 0) stub_fn_00acbf3c(t, o, b, 0, c); else { Md_00acc2d0* m = o->m; if (unlikely(m->ty == 16) && likely(m->a == 0) && m->id == (u32)q) { m->ow = 0; } else { if (likely(q->n != 0)) q->n->open(o); } } }
// as ._Z10f_00acc2d0P10T_00acc2d0P11Op_00acc2d0PvS3_S3_ 00acc2d0
