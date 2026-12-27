#include "wkc2.h"
struct Ex_000c3c6c { virtual ~Ex_000c3c6c() __asm__("fn_01056694"); virtual const char* what(); }; struct A_000c3c6c : Ex_000c3c6c { int x; virtual ~A_000c3c6c() {} virtual const char* what(); }; struct B_000c3c6c : A_000c3c6c { virtual ~B_000c3c6c() {} virtual const char* what(); }; extern "C" void fn_010566a4(void*, u32);
struct C_000c3c6c : B_000c3c6c {  void* p; virtual ~C_000c3c6c(); virtual const char* what(); void operator delete(void* p, __SIZE_TYPE__ n) { fn_010566a4(p, n); } }; C_000c3c6c::~C_000c3c6c() { p = 0; }
