extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr { void* f_0; };
extern __thread tlsr tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));
extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec")));
struct O { int z[2]; int mode; int n; int y[2]; HkLock l; void in() { if (tls_00c924ac_0 != 0x23DF4554) { l.lock(); n = 1; tls_00c924ac_0 = 0x23DF4554; } else n++; } void out() { if (--n <= 0) { tls_00c924ac_0 = 0; l.unlock(); } } };
extern O* G;
struct R { virtual void z(); virtual void del(); u16 size; s16 refs; };
extern "C" void fn_00c922e8(R* r) { if (r->size == 0) return; if (r->refs == 1) { r->refs = 0; r->del(); return; } O* o = G; if (o->mode == 1 && tls_00c924ac_0 != 0x23DF4554) { o->in(); r->refs--; o->out(); } else r->refs--; }
// as .fn_00c922e8 00c922e8
