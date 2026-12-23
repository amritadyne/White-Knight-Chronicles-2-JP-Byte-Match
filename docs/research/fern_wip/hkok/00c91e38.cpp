extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr { void* f_0; };
extern __thread tlsr tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));
extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec")));
struct O { int z[2]; int mode; int n; int y[2]; HkLock l; void in() { if (tls_00c924ac_0 != 0x23DF4554) { l.lock(); n = 1; tls_00c924ac_0 = 0x23DF4554; } else n++; } void out() { if (--n <= 0) { tls_00c924ac_0 = 0; l.unlock(); } } };
extern O* G;
struct R { virtual void z(); virtual void del(); void add() { if (size) refs++; } void rem() { if (size) { if (--refs == 0) del(); } } u16 size; s16 refs; };
extern "C" void fn_00c91e38(R** p, int n, int st) { O* o = G; if (o->mode && tls_00c924ac_0 != 0x23DF4554) { o->in(); for (int i = 0; i < n; i++) { (*p)->rem(); p = (R**)((char*)p + st); } o->out(); } else { for (int i = 0; i < n; i++) { (*p)->rem(); p = (R**)((char*)p + st); } } }
// as .fn_00c91e38 00c91e38
