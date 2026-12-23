#include "wkc2_ref.h"

inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void* p, void* q) __asm__("fn_00bc39d0");
extern "C" void* fn_00c1bf3c(void*);
struct Q { Q(void*, void*) __asm__("fn_002dae54"); int x; };
struct T { int a[9]; int b; };
extern "C" Q* fn_002d8c30(T* t, void* a, void* b) { Q* q = 0; void* m = fn_00c1bf3c(&t->b); if (m) q = new (m) Q(a, b); return q; }
// as .fn_002d8c30 002d8c30
