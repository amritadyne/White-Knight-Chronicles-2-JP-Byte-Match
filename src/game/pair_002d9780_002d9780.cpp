#include "wkc2.h"
#include "wkc2_vmath.h"
typedef int TN;
#define OP !=
extern "C" { extern u32 g_any;
void fn_002db5a4(void*); void fn_002db600(void*); void fn_002db51c(void*); void fn_002d7340(void*);int __attribute__((noinline)) stub_002d9410(void* a, int b) { return g_any; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct E1 { char c[32]; }; struct E2 { char c[36]; }; struct E3 { char c[16]; }; struct Q { char* p; }; struct P { Q* q; }; struct A { P* p; void* a; void* b; void* c; u32 o1, o2, o3; void* d; void* e; };
extern "C" void fn_002d9780(A* a) { TN n1 = stub_002d9410(a, 1); TN n2 = stub_002d9410(a, 2); TN n3 = stub_002d9410(a, 0); char* s = a->p->q->p; u32 o1 = a->o1, o2 = a->o2, o3 = a->o3; E1* e1 = (E1*)(s + o1); for (TN i = 0; i OP n1; i++) fn_002db5a4(e1++); E2* e2 = (E2*)(s + o2); for (TN i = 0; i OP n2; i++) fn_002db600(e2++); E3* e3 = (E3*)(s + o3); for (TN i = 0; i OP n3; i++) fn_002db51c(e3++); fn_002d7340(a->a); fn_002d7340(a->b); fn_002d7340(a->c); fn_002d7340(a->p); if (a->d) { fn_002d7340(a->d); a->d = 0; } if (a->e) { fn_002d7340(a->e); a->e = 0; } }
