#include "wkc2.h"
struct Ex_000c3784 { virtual ~Ex_000c3784() __asm__("fn_01056694"); virtual const char* what(); }; struct A_000c3784 : Ex_000c3784 { int x; virtual ~A_000c3784() {} virtual const char* what(); }; struct B_000c3784 : A_000c3784 { virtual ~B_000c3784() {} virtual const char* what(); }; extern "C" void fn_010566a4(void*, u32);
struct C_000c3784 : B_000c3784 {  void* p; virtual ~C_000c3784(); virtual const char* what(); void operator delete(void* p, __SIZE_TYPE__ n) { fn_010566a4(p, n); } }; C_000c3784::~C_000c3784() { p = 0; }
