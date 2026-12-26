#include "wkc2.h"
extern "C" void stub_any();
#include "wkc2_ref.h"
struct Eb { char p[68]; Eb() __asm__("fn_000c3844"); virtual ~Eb(); };
struct E : Eb { u32 f72, f76, f80; char q[128]; virtual ~E(); };
struct D_004ce9ac { char p[48]; E e[15]; char q[60]; Res a, b, c; ~D_004ce9ac(); };
D_004ce9ac::~D_004ce9ac() { }
struct D_004ceb50 { char p[48]; E e[15]; char q[60]; Res a, b, c; ~D_004ceb50(); };
D_004ceb50::~D_004ceb50() { }
