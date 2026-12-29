#include "wkc2.h"
extern "C" __attribute__((noinline)) void stub_0097fd1c(void* a0) { __asm__ __volatile__("" : : "r"(a0)); }
extern "C" __attribute__((noinline)) void stub_0097fbb8(void* a0) { __asm__ __volatile__("" : : "r"(a0)); }
extern "C" __attribute__((noinline)) void stub_0097fd68(void* a0) { __asm__ __volatile__("" : : "r"(a0)); }
extern "C" __attribute__((noinline)) void stub_0097fbd4(void* a0) { __asm__ __volatile__("" : : "r"(a0)); }
extern "C" void fn_00bc3c80(void*);
extern "C" __attribute__((noinline)) void stub_00985964(void* a0, void* a1) { fn_00bc3c80(0); __asm__ __volatile__("" : : "r"(a0), "r"(a1)); }

struct B0 { char q[12]; virtual void k(); B0() { stub_0097fbb8(this); } ~B0() { stub_0097fbd4(this); } };
struct A0 { virtual void k(); char q[12]; u32 k16, k20, k24, k28; A0() { stub_0097fbb8(this); } ~A0() { stub_0097fbd4(this); } };
struct A1 : A0 { A1() { stub_0097fd1c(this); stub_0097fd1c(this); } ~A1() { stub_0097fd68(this); } virtual void k(); };
struct S { u32 k0, k4; char q[28]; u32 k36; };
extern "C" int fn_00985f9c(char* w, S* s, u32 f) { if (!s) return 0; A1 a; a.k16 = s->k4; a.k28 = s->k36; a.k24 |= 2; if (f) a.k24 |= 4; else a.k24 &= ~4; stub_00985964(w + 272, &a); return 1; }