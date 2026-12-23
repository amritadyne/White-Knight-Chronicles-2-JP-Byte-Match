extern "C" void stub_any();
#include "wkc2_lock.h"
struct tlsr { void* f_0; };
extern __thread tlsr tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));
extern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec")));
extern "C" { void fn_00c8e590(void*, int, void*, int); void* fn_00c8e418(void*, int, int); }
struct FL { void* head; int n; void put(void* p) { n++; *(void**)p = head; head = p; } };
struct Mem { char w[36]; int lim; FL f[8]; void* get4() { FL* q = &f[4]; void* p = q->head; if (p) { q->n--; q->head = *(void**)p; return p; } return fn_00c8e418(this, 4, 22); } void put4(void* p) { if (f[4].n < lim) { FL* q = &f[4]; q->put(p); } else fn_00c8e590(this, 4, p, 22); } };
extern HkLock g_list;
struct Nd : LockNode { Nd(int s, LockBase* o) { spin = s; next = 0; prev = 0; g_list.lock(); prev = g_list.node.prev; if (prev) prev->node.next = o; g_list.node.prev = o; next = &g_list; g_list.unlock(); } };
struct LA : LockAttr { LA() { recursive = 32; shared = 0; protocol = 2; } };
static inline void at(LockAttr& t) { t.recursive = 32; t.shared = 0; t.protocol = 2; }
struct Cs { int kind; int depth; u64 owner; char mutex[24]; LockBase* self; Nd node; static void* operator new(__typeof__(sizeof(0))) { return ((Mem*)tls_00bdd1b0_0.f_0)->get4(); } Cs(int s) : node(s, (LockBase*)this) { LockAttr t; t.recursive = 32; t.shared = 0; t.protocol = 2; if (fn_0105afe8(mutex, &t) == 0) { owner = -1; fn_01057a68(this); self = (LockBase*)this; } } };
extern "C" void fn_00cb9cb8(void*);
struct T { int w[2]; int s[2]; Cs* l; };
extern "C" void fn_00e880b8(T* t, int n) { if (t->l == 0) { t->l = new Cs(n); fn_00cb9cb8(t->s); } }
// as .fn_00e880b8 00e880b8
