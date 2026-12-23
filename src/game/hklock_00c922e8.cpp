extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr_00c922e8 { void* f_0; };
extern __thread tlsr_00c922e8 tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));
extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec")));
struct O_00c922e8 { int z[2]; int mode; int n; int y[2]; HkLock l; void in() { if (tls_00c924ac_0 != 0x23DF4554) { l.lock(); n = 1; tls_00c924ac_0 = 0x23DF4554; } else n++; } void out() { if (--n <= 0) { tls_00c924ac_0 = 0; l.unlock(); } } };
extern O_00c922e8* G;
struct R_00c922e8 { virtual void z(); virtual void del(); u16 size; s16 refs; };
extern "C" void fn_00c922e8(R_00c922e8* r) { if (r->size == 0) return; if (r->refs == 1) { r->refs = 0; r->del(); return; } O_00c922e8* o = G; if (o->mode == 1 && tls_00c924ac_0 != 0x23DF4554) { o->in(); r->refs--; o->out(); } else r->refs--; }
// as .fn_00c922e8 00c922e8
