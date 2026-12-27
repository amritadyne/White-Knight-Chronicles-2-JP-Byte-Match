extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr_00c91744 { void* f_0; };
extern __thread tlsr_00c91744 tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));
extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec")));
extern "C" void fn_00c8f930(void*, void*, int, int);
struct RO_00c91744 { u16 size; s16 refs; virtual ~RO_00c91744() {} void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO_00c91744*)p)->size, 1); } };
struct Mid_00c91744 : RO_00c91744 { virtual ~Mid_00c91744() {} };
extern HkLock g_list;
struct Cs_00c91744 : HkLock { ~Cs_00c91744() { fn_0105b1c8(mutex); lock_unlink(&node, &g_list); } };
struct D_00c91744 : Mid_00c91744 { int w[4]; Cs_00c91744 l; virtual ~D_00c91744(); };
D_00c91744::~D_00c91744() {}
// as ._ZN10D_00c91744D1Ev 00c91744
