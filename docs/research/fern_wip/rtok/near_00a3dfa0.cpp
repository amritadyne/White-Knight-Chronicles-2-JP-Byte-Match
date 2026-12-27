#include "wkc2.h"
struct T14 { int a[14]; }; struct Gt { int m_0; void* m_4; void (*m_8)(u64, int); int m_12; T14 m_16; int y0[2]; char m_80[548]; int m_628; }; extern "C" { extern Gt g_01533e90_; }
struct Ft { u32 (*m_0)(); void (*m_4)(); }; extern "C" { extern Ft* g_0153165c_; void* fn_00bc80a0(void*, int, u32); void* memset(void*, int, u32); }
static void __attribute__((noinline)) stub_00a3def8() { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00a3df4c() { __asm__ volatile ("" : : : "memory"); }
static void __attribute__((noinline)) stub_00a3dd4c() { __asm__ volatile ("" : : : "memory"); }
void f() { if (g_01533e90_.m_628 > 0) { stub_00a3def8(); stub_00a3df4c(); if (--g_01533e90_.m_628 == 0) { g_0153165c_->m_4(); stub_00a3dd4c(); g_01533e90_.m_0 = 0; g_01533e90_.m_4 = 0; g_01533e90_.m_8 = 0; fn_00bc80a0(g_01533e90_.m_80, 0, 548); } } }
// as ._Z1fv 00a3dfa0
