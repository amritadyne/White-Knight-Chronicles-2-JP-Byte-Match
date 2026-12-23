#include "wkc2.h"
void operator delete(void* p) throw() __asm__("fn_01056574");

struct E { char p[24]; ~E() throw() __asm__("stub_0080e9cc"); };
__attribute__((noinline)) E::~E() throw() { __asm__(""); }
struct Bs { virtual ~Bs() throw() __asm__("fn_00bc7f40"); char p[56]; };
struct D : Bs { E e[256]; virtual ~D() throw(); };
D::~D() throw() {}
// as ._ZN1DD0Ev 00810978
// as ._ZN1DD1Ev 008109f8
// as ._ZN1DD2Ev 00810a68
