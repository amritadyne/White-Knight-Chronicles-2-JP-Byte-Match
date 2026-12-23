extern "C" void stub_any();
#include "wkc2_ref.h"

struct Rt_00808430 { virtual ~Rt_00808430() {} };
extern "C" void __attribute__((noinline)) stub_00805ecc(void* p0) { stub_any(); }
extern "C" void fn_0080e9cc(void*);
struct E_00808430 { char p[24]; ~E_00808430() { fn_0080e9cc(this); } };
struct D_00808430 : Rt_00808430 { char p[11436]; E_00808430 e[32]; virtual ~D_00808430(); };
D_00808430::~D_00808430() { stub_00805ecc(this); }
// as ._ZN10D_00808430D10E_00808430v 00808430
