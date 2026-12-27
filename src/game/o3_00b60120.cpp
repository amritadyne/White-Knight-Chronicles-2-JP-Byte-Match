extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b60120> struct Ar_00b60120 { T_00b60120* d; int n; int cap; T_00b60120& operator[](int i) { return d[i]; } };
struct V_00b60120 { virtual void v0(); virtual void v1(); virtual void v2(); virtual u8 nx(int); virtual void a4(); virtual void a5(); virtual int ty();  virtual void x0();  virtual void x1();  virtual void x2();  virtual void x3();  virtual void x4();  virtual void x5();  virtual void x6(); virtual void* id(); };
struct N_00b60120 { void* a; int b, c; N_00b60120* nx; };
struct T_00b60120 { int z[8]; int cnt; N_00b60120* hd; char* b; u32 e, p; N_00b60120* tl; int r; };
extern "C" void* fn_00b63da8(void*);
extern "C" { static __attribute__((noinline)) void stub_00b5fd84(T_00b60120* a, V_00b60120* b) { __asm__ volatile ("" :  : "r"(a), "r"(b) : "memory"); } }
extern "C" void fn_00b60120(T_00b60120* t, V_00b60120* v) { void* z = v->id(); u32 p = t->p; N_00b60120* n = 0; if (t->e > p + 16) { t->p = p + 16; n = (N_00b60120*)(t->b + p); } n->a = 0; n->b = 0; n->c = 0; n->nx = 0; n->a = fn_00b63da8(z); if (t->hd == 0) t->hd = n; else t->tl->nx = n; t->tl = n; t->cnt++; v->a4(); while (v->nx(0)) { if (v->ty() == 12) stub_00b5fd84(t, v); } v->a5(); t->r = 0; }
// as .fn_00b60120 00b60120
