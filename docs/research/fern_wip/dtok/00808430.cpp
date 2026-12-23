extern "C" void stub_any();
#include "wkc2_ref.h"

struct Rt { virtual ~Rt() {} };
extern "C" void __attribute__((noinline)) stub_00805ecc(void* p0) { stub_any(); }
extern "C" void fn_0080e9cc(void*);
struct E { char p[24]; ~E() { fn_0080e9cc(this); } };
struct D : Rt { char p[11436]; E e[32]; virtual ~D(); };
D::~D() { stub_00805ecc(this); }
// as ._ZN1DD1Ev 00808430
