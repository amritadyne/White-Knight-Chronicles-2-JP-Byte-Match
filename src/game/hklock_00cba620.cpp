extern "C" void stub_any();
#include "wkc2_lock.h"
struct R_00cba620 { int a; s16 n; u16 k; };
extern HkLock* G;
extern "C" int fn_00cba620(R_00cba620* r) { int f = 1; if (r->a != -47) { HkLock* l = G; l->lock(); f = (int)fn_00cb70b0() == r->a; l->unlock(); } return f; }
// as .fn_00cba620 00cba620
