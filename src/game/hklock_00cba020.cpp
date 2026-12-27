extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr_00cba020 { void* f_0; };
extern __thread tlsr_00cba020 tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));
extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec")));
extern "C" { void fn_00c8e590(void*, int, void*, int); void* fn_00c8e418(void*, int, int); }
struct FL_00cba020 { void* head; int n; void put(void* p) { n++; *(void**)p = head; head = p; } };
struct Mem_00cba020 { char w[36]; int lim; FL_00cba020 f[8]; void* get4() { FL_00cba020* q = &f[4]; void* p = q->head; if (p) { q->n--; q->head = *(void**)p; return p; } return fn_00c8e418(this, 4, 22); } void put4(void* p) { if (f[4].n < lim) { FL_00cba020* q = &f[4]; q->put(p); } else fn_00c8e590(this, 4, p, 22); } };
extern HkLock g_list;
struct Nd_00cba020 : LockNode { Nd_00cba020(int s, LockBase* o) { spin = s; next = 0; prev = 0; g_list.lock(); prev = g_list.node.prev; if (prev) prev->node.next = o; g_list.node.prev = o; next = &g_list; g_list.unlock(); } };
struct LA_00cba020 : LockAttr { LA_00cba020() { recursive = 32; shared = 0; protocol = 2; } };
static inline void at(LockAttr& t) { t.recursive = 32; t.shared = 0; t.protocol = 2; }
struct Cs_00cba020 { int kind; int depth; u64 owner; char mutex[24]; LockBase* self; Nd_00cba020 node; static void* operator new(__typeof__(sizeof(0))) { return ((Mem_00cba020*)tls_00bdd1b0_0.f_0)->get4(); } Cs_00cba020(int s) : node(s, (LockBase*)this) { LockAttr t; t.recursive = 32; t.shared = 0; t.protocol = 2; if (fn_0105afe8(mutex, &t) == 0) { owner = -1; fn_01057a68(this); self = (LockBase*)this; } } };
extern Cs_00cba020* G;
extern "C" void fn_00cba020() { G = new Cs_00cba020(1000); }
// as .fn_00cba020 00cba020
