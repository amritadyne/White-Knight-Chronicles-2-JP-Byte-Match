// Deleting destructor; the block goes back to the per-thread free list.
#include "wkc2.h"
struct TM; extern "C" void fn_00bc3a90(TM* t, int k, void* p, u32 n);
struct N { N* next; };
struct TM { u32 z[9]; int max; u32 y[2]; struct FL { N* head; int n; void put(void* p) { N* q = (N*)p; N* h = head; q->next = h; ++n; head = q; } } f; void rel(void* o) { if (f.n >= max) fn_00bc3a90(this, 1, o, 32); else f.put(o); } };
extern __thread TM* tls;
struct B { virtual void k(); virtual ~B() { } u32 z[7]; };
struct Y : B { virtual ~Y() { } };
extern "C" void fn_00bdc7c0(Y* o) { o->Y::~Y(); tls->rel(o); }
