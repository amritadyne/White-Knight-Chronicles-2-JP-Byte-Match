#include "wkc2.h"
extern "C" { void fn_00bcdc40(void*) throw(); } void operator delete[](void* p) throw() __asm__("fn_01056974"); 
struct R_00c64960_00c64960 { static void operator delete(void* p) __asm__("fn_00bc8190"); virtual ~R_00c64960_00c64960() {} };
struct Q_00c64960_00c64960 : R_00c64960_00c64960 { virtual ~Q_00c64960_00c64960() {} };
struct T_00c64960_00c64960 : Q_00c64960_00c64960 { u32 a; short* t; u32 b, e; int d; virtual ~T_00c64960_00c64960(); };
T_00c64960_00c64960::~T_00c64960_00c64960() { if (d > 0) fn_00bcdc40((void*)t); else if (d < 0) delete[] t; }
// as ._ZN19T_00c64960_00c64960D0Ev 00c64960
