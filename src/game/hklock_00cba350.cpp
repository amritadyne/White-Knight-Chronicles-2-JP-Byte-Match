extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr_00cba350 { void* f_0; };
extern __thread tlsr_00cba350 tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));
extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec")));
extern "C" { void fn_00c8e590(void*, int, void*, int); }
struct FL_00cba350 { void* head; int n; void put(void* p) { n++; *(void**)p = head; head = p; } };
struct Mem_00cba350 { char w[36]; int lim; FL_00cba350 f[8]; void put4(void* p) { if (f[4].n < lim) { FL_00cba350* q = &f[4]; q->put(p); } else fn_00c8e590(this, 4, p, 22); } };
extern HkLock g_list;
struct Cs_00cba350 : HkLock { void operator delete(void* p) { ((Mem_00cba350*)tls_00bdd1b0_0.f_0)->put4(p); } ~Cs_00cba350() { fn_0105b1c8(mutex); lock_unlink(&node, &g_list); } };
extern Cs_00cba350* G;
extern "C" void fn_00cba350() { if (!G) return; delete G; G = 0; }
// as .fn_00cba350 00cba350
