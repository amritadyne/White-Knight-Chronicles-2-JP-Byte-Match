#include "wkc2_ref.h"

inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void* p, void* q) __asm__("fn_00bc39d0");
extern "C" void* fn_00c1bf3c(void*);
struct Q_002d8c30 { Q_002d8c30(void*, void*) __asm__("fn_002dae54"); int x; };
struct T_002d8c30 { int a[9]; int b; };
extern "C" Q_002d8c30* fn_002d8c30(T_002d8c30* t, void* a, void* b) { Q_002d8c30* q = 0; void* m = fn_00c1bf3c(&t->b); if (m) q = new (m) Q_002d8c30(a, b); return q; }
// as .fn_002d8c30 002d8c30
