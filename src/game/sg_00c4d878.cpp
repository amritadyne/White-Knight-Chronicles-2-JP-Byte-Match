#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_0097fcf8(void*) { __asm__ volatile ("" : : : "memory"); } static void __attribute__((noinline)) stub_0097fc90(void*) { __asm__ volatile ("" : : : "memory"); } static void __attribute__((noinline)) stub_0097fbd4(void*) { __asm__ volatile ("" : : : "memory"); } }
struct R_00c4d878 { static void operator delete(void* p) __asm__("fn_00bc8190"); virtual ~R_00c4d878() { stub_0097fbd4(this); } }; struct A_00c4d878 : R_00c4d878 { virtual ~A_00c4d878() { stub_0097fc90(this); } }; struct OT_00c4d878_00c4d878 : A_00c4d878 { virtual ~OT_00c4d878_00c4d878(); }; OT_00c4d878_00c4d878::~OT_00c4d878_00c4d878() { stub_0097fcf8(this); }
// as ._ZN20OT_00c4d878_00c4d878D0Ev 00c4d878
