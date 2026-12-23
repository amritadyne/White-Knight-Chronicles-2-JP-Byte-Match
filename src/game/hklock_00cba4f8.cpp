extern "C" void stub_any();
#include "wkc2_lock.h"
struct R_00cba4f8 { int a; s16 n; u16 k; };
extern HkLock* G;
extern "C" void fn_00cba4f8(R_00cba4f8* r) { if (r->a != -47) { HkLock* l = G; l->lock(); --r->n; r->k >>= 1; if (r->n == 0) r->a = -15; l->unlock(); } }
// as .fn_00cba4f8 00cba4f8
