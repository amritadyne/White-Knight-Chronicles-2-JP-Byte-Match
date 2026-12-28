#include "wkc2.h"
extern "C" { void fn_00bcdc40(void*) throw(); } void operator delete[](void* p) throw() __asm__("fn_01056974"); 
struct R_00c648d8_00c648d8 { static void operator delete(void* p) __asm__("fn_00bc8190"); virtual ~R_00c648d8_00c648d8() {} };
struct Q_00c648d8_00c648d8 : R_00c648d8_00c648d8 { virtual ~Q_00c648d8_00c648d8() {} };
struct T_00c648d8_00c648d8 : Q_00c648d8_00c648d8 { u32 a; short* t; u32 b, e; int d; virtual ~T_00c648d8_00c648d8(); };
T_00c648d8_00c648d8::~T_00c648d8_00c648d8() { if (d > 0) fn_00bcdc40((void*)t); else if (d < 0) delete[] t; }
// as ._ZN19T_00c648d8_00c648d8D1Ev 00c648d8
