#include "wkc2.h"
extern "C" static void __attribute__((noinline)) stub_0080fef8(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" { extern void* g_01362130[]; void fn_00bc2f10(void*, const char*, int); }
struct B0 { virtual void k(); char n[32]; char q[24]; B0() __asm__("fn_00bc7f30"); ~B0() __asm__("fn_00bc7f40"); };
extern "C" static void __attribute__((noinline)) stub_0080e9a4(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" static void __attribute__((noinline)) stub_0080e9cc(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
struct EL { char q[24]; EL() throw() { stub_0080e9a4(this); } ~EL() throw() { stub_0080e9cc(this); } };
struct E2 : EL { E2() {} ~E2() {} };struct D_00810694 : B0 { EL e[256]; char q1[12]; u32 k6216; D_00810694(); virtual void k(); };
D_00810694::D_00810694() { k6216 = 0; stub_0080fef8(this); fn_00bc2f10((char*)this + 4, "LiveLogMenu", 32); ((char*)this)[35] = 0; }
