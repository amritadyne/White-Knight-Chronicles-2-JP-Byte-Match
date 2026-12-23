extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr { void* f_0; };
extern __thread tlsr tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));
extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec")));
extern "C" { void fn_00c8e590(void*, int, void*, int); }
struct FL { void* head; int n; void put(void* p) { n++; *(void**)p = head; head = p; } };
struct Mem { char w[36]; int lim; FL f[8]; void put4(void* p) { if (f[4].n < lim) { FL* q = &f[4]; q->put(p); } else fn_00c8e590(this, 4, p, 22); } };
extern HkLock g_list;
struct Cs : HkLock { void operator delete(void* p) { ((Mem*)tls_00bdd1b0_0.f_0)->put4(p); } ~Cs() { fn_0105b1c8(mutex); lock_unlink(&node, &g_list); } };
extern Cs* G;
extern "C" void fn_00cba350() { if (!G) return; delete G; G = 0; }
// as .fn_00cba350 00cba350
