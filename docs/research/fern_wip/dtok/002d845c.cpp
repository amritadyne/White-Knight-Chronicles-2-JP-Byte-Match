#include "wkc2_ref.h"

inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void* p, void* q) __asm__("fn_00bc39d0");
extern "C" void* fn_00c1bd10(void*);
struct Q { Q(void*) __asm__("fn_002da58c"); int x; };
struct T { int a; int b; };
extern "C" Q* fn_002d845c(T* t, void* a) { Q* q = 0; void* m = fn_00c1bd10(&t->b); if (m) q = new (m) Q(a); return q; }
// as .fn_002d845c 002d845c
