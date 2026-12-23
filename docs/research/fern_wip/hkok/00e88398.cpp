extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr { void* f_0; };
extern __thread tlsr tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));
extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec")));
extern "C" { void fn_00c8e590(void*, int, void*, int); }
struct FL { void* head; int n; void put(void* p) { n++; *(void**)p = head; head = p; } };
struct Mem { char w[36]; int lim; FL f[8]; void put4(void* p) { if (f[4].n < lim) { FL* q = &f[4]; q->put(p); } else fn_00c8e590(this, 4, p, 22); } };
extern "C" void fn_00c8f930(void*, void*, int, int);
struct RO { u16 size; s16 refs; virtual ~RO() {} void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO*)p)->size, 34); } };
struct Mid : RO { virtual ~Mid() {} };
extern HkLock g_list;
struct Cs : HkLock { void operator delete(void* p) { ((Mem*)tls_00bdd1b0_0.f_0)->put4(p); } ~Cs() { fn_0105b1c8(mutex); lock_unlink(&node, &g_list); } };
static inline void fr(Cs*& p) { delete p; p = 0; }
static inline void fr2(Cs** p) { if (*p) { delete *p; } *p = 0; }
struct D : Mid { int w[2]; Cs* l; void cl() { delete l; l = 0; } virtual ~D(); };
D::~D() { if (l) { delete l; l = 0; } }
// as ._ZN1DD1Ev 00e88398
