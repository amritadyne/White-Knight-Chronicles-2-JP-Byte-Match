extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr { void* f_0; };
extern __thread tlsr tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));
extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec")));
extern "C" { void* fn_00c8f588(void*, int, int); void fn_00cb9cb8(void*); void fn_00c8f930(void*, void*, int, int); }
extern HkLock g_list;
typedef Section<HkLock, &g_list> Cs;
struct RO { u16 size; s16 refs; RO() : refs(1) {} virtual ~RO() {} void rem() { if (size) { if (--refs == 0) delete this; } } void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO*)p)->size, 1); } static void* operator new(__typeof__(sizeof(0)) n) { RO* p = (RO*)fn_00c8f588(tls_00bdd1b0_0.f_0, n, 1); p->size = n; return p; } };
struct RR { int a; s16 n; u16 k; RR() { a = -47; n = 0; } };
struct O : RO { int mode; int n; RR h; Cs l; O(int m) : l(4000) { mode = m; fn_00cb9cb8(&h); n = 0; } virtual ~O(); };
extern "C" O* fn_00c91aa8() { return new O(1); }
// as .fn_00c91aa8 00c91aa8
