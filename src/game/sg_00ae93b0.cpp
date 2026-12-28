#include "wkc2.h"
struct M_00ae93b0 { ~M_00ae93b0(); int z; }; extern "C" { static void __attribute__((noinline)) stub_00ae80e8(void*) { __asm__ volatile ("" : : : "memory"); } }
struct R_00ae93b0_00ae93b0 { virtual ~R_00ae93b0_00ae93b0() {} static void operator delete(void* p) __asm__("fn_00bc8190"); }; struct H_00ae93b0_00ae93b0 : R_00ae93b0_00ae93b0 { };
struct OT_00ae93b0_00ae93b0 : H_00ae93b0_00ae93b0 { u32 z[3]; M_00ae93b0 m; virtual ~OT_00ae93b0_00ae93b0(); };
OT_00ae93b0_00ae93b0::~OT_00ae93b0_00ae93b0() { stub_00ae80e8(this); }
// as ._ZN20OT_00ae93b0_00ae93b0D0Ev 00ae93b0
// as ._ZN20OT_00ae93b0_00ae93b0D1Ev 00ae9428
// as ._ZN20OT_00ae93b0_00ae93b0D2Ev 00ae948c
