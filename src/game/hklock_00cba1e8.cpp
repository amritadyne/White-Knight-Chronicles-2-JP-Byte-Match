extern "C" void stub_any();
#include "wkc2_lock.h"
struct R_00cba1e8 { int a; s16 n; u16 k; };
extern HkLock* G;
extern "C" void fn_00cba1e8(R_00cba1e8* r) { if (r->a == -47) return; HkLock* l = G; l->lock(); int id = (int)fn_00cb70b0(); r->k = (r->k << 1) | 1; r->n++; if (r->a == -15) r->a = id; l->unlock(); }
// as .fn_00cba1e8 00cba1e8
