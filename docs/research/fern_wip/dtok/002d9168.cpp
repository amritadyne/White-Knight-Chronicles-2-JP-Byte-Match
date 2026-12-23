#include "wkc2_ref.h"

inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void* p, void* q) __asm__("fn_00bc39d0");
extern "C" void* fn_00c1c31c(void*);
struct Q { Q(void*, u16) __asm__("fn_002d8d9c"); int x; };
struct T { int a[4]; int b; };
static T G_t;
extern "C" Q* fn_002d9168(void* a, u16 b) { Q* q = 0; void* m = fn_00c1c31c(&G_t.b); if (m) q = new (m) Q(a, b); return q; }
// as .fn_002d9168 002d9168
