#include "wkc2.h"
struct S; struct T { union { struct { u32 k0, k4, k8; }; u32 b[3]; }; u32 a[24]; };
struct X { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual u32 v7(int);  };
extern "C" static u16 __attribute__((noinline)) stub_003fa250(S* p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static u16 __attribute__((noinline)) stub_003fa2a0(S* p0) { u16 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static X* __attribute__((noinline)) stub_003fd1c8(S* p0, u16 p1) { X* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static X* __attribute__((noinline)) stub_003fcdbc(S* p0, u16 p1) { X* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" T fn_003fda94(S* s) { T t; t.k0 = 0; t.k4 = 0; t.k8 = 0; for (int i = 0; i < 24; i++) t.a[i] = 0; u16 n = stub_003fa250(s); for (int i = 0; i != n; i++) { X* x = stub_003fd1c8(s, i); if (x) t.b[i] = x->v7(3); } n = stub_003fa2a0(s); { u32* p = t.a; for (int i = 0; i != n; i++, p++) { X* x = stub_003fcdbc(s, i); if (x) *p = x->v7(3); } } return t; }
