extern "C" void stub_any();
#include "wkc2.h"
extern "C" void fn_00ae542c(void*);
struct B_00ae81e4 { virtual void v0(); u32 z[12]; B_00ae81e4() __asm__("fn_00ae542c"); };
struct stub_D_00ae81e4 : B_00ae81e4 { virtual void v0(); stub_D_00ae81e4(); };
inline stub_D_00ae81e4::stub_D_00ae81e4() {}
stub_D_00ae81e4* f_00ae81e4() { return new stub_D_00ae81e4; }
// as ._Z10f_00ae81e4v 00ae81e4
