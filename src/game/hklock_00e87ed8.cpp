extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr_00e87ed8 { void* f_0; };
extern __thread tlsr_00e87ed8 tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));
extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec")));
extern "C" { void fn_00c8e590(void*, int, void*, int); }
struct FL_00e87ed8 { void* head; int n; void put(void* p) { n++; *(void**)p = head; head = p; } };
struct Mem_00e87ed8 { char w[36]; int lim; FL_00e87ed8 f[8]; void put4(void* p) { if (f[4].n < lim) { FL_00e87ed8* q = &f[4]; q->put(p); } else fn_00c8e590(this, 4, p, 22); } };
extern "C" void fn_00c8f930(void*, void*, int, int);
struct RO_00e87ed8 { u16 size; s16 refs; virtual ~RO_00e87ed8() {} void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO_00e87ed8*)p)->size, 34); } };
struct Mid_00e87ed8 : RO_00e87ed8 { virtual ~Mid_00e87ed8() {} };
extern HkLock g_list;
struct Cs_00e87ed8 : HkLock { void operator delete(void* p) { ((Mem_00e87ed8*)tls_00bdd1b0_0.f_0)->put4(p); } ~Cs_00e87ed8() { fn_0105b1c8(mutex); lock_unlink(&node, &g_list); } };
static inline void fr(Cs_00e87ed8*& p) { delete p; p = 0; }
static inline void fr2(Cs_00e87ed8** p) { if (*p) { delete *p; } *p = 0; }
struct D_00e87ed8 : Mid_00e87ed8 { int w[2]; Cs_00e87ed8* l; void cl() { delete l; l = 0; } virtual ~D_00e87ed8(); };
D_00e87ed8::~D_00e87ed8() { if (l) { delete l; l = 0; } }
// as ._ZN10D_00e87ed8D1Ev 00e87ed8
