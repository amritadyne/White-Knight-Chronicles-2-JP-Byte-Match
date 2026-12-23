extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr_00c9194c { void* f_0; };
extern __thread tlsr_00c9194c tls_00bdd1b0_0;
extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec")));
extern "C" void fn_00c8f930(void*, void*, int, int);
struct RO_00c9194c { u16 size; s16 refs; virtual ~RO_00c9194c() {} void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO_00c9194c*)p)->size, 1); } };
struct Mid_00c9194c : RO_00c9194c { virtual ~Mid_00c9194c() {} };
extern HkLock g_list;
struct Cs_00c9194c : HkLock { ~Cs_00c9194c() { fn_0105b1c8(mutex); lock_unlink(&node, &g_list); } };
struct D_00c9194c : Mid_00c9194c { int w[4]; Cs_00c9194c l; virtual ~D_00c9194c(); };
D_00c9194c::~D_00c9194c() {}
// as ._ZN10D_00c9194cD0Ev 00c9194c
