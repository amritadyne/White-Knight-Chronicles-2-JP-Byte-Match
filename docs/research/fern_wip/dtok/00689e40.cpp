#include "wkc2_ref.h"

struct Rt { virtual ~Rt() {} };
extern "C" void fn_00bc3490(u32, u32);
struct S { u32 a, b; void close() { u32 y = b, x = a; if (y && x) fn_00bc3490(y, x); b = 0; a = 0; } ~S() { close(); } };
struct D : Rt { char p[132]; S s; virtual ~D(); };
D::~D() {}
// as ._ZN1DD1Ev 00689e40
