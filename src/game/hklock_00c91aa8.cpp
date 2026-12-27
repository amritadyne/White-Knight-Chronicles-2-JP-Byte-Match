extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr_00c91aa8 { void* f_0; };
extern __thread tlsr_00c91aa8 tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));
extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec")));
extern "C" { void* fn_00c8f588(void*, int, int); void fn_00cb9cb8(void*); void fn_00c8f930(void*, void*, int, int); }
extern HkLock g_list;
typedef Section<HkLock, &g_list> Cs;
struct RO_00c91aa8 { u16 size; s16 refs; RO_00c91aa8() : refs(1) {} virtual ~RO_00c91aa8() {} void rem() { if (size) { if (--refs == 0) delete this; } } void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO_00c91aa8*)p)->size, 1); } static void* operator new(__typeof__(sizeof(0)) n) { RO_00c91aa8* p = (RO_00c91aa8*)fn_00c8f588(tls_00bdd1b0_0.f_0, n, 1); p->size = n; return p; } };
struct RR_00c91aa8 { int a; s16 n; u16 k; RR_00c91aa8() { a = -47; n = 0; } };
struct O_00c91aa8 : RO_00c91aa8 { int mode; int n; RR_00c91aa8 h; Cs l; O_00c91aa8(int m) : l(4000) { mode = m; fn_00cb9cb8(&h); n = 0; } virtual ~O_00c91aa8(); };
extern "C" O_00c91aa8* fn_00c91aa8() { return new O_00c91aa8(1); }
// as .fn_00c91aa8 00c91aa8
