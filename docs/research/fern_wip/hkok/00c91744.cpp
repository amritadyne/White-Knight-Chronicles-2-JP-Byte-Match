extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr { void* f_0; };
extern __thread tlsr tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));
extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec")));
extern "C" void fn_00c8f930(void*, void*, int, int);
struct RO { u16 size; s16 refs; virtual ~RO() {} void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO*)p)->size, 1); } };
struct Mid : RO { virtual ~Mid() {} };
extern HkLock g_list;
struct Cs : HkLock { ~Cs() { fn_0105b1c8(mutex); lock_unlink(&node, &g_list); } };
struct D : Mid { int w[4]; Cs l; virtual ~D(); };
D::~D() {}
// as ._ZN1DD1Ev 00c91744
