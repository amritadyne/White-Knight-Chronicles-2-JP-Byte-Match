#include "wkc2.h"
void operator delete(void* p) throw() __asm__("fn_01056574");

struct stub_E_00810978 { char p[24]; ~stub_E_00810978() throw() __asm__("stub_0080e9cc"); };
__attribute__((noinline)) stub_E_00810978::~stub_E_00810978() throw() { __asm__(""); }
struct Bs_00810978 { virtual ~Bs_00810978() throw() __asm__("fn_00bc7f40"); char p[56]; };
struct D_00810978 : Bs_00810978 { stub_E_00810978 e[256]; virtual ~D_00810978() throw(); };
D_00810978::~D_00810978() throw() {}
// as ._ZN10D_00810978D0Ev 00810978
// as ._ZN10D_00810978D1Ev 008109f8
// as ._ZN10D_00810978D2Ev 00810a68
