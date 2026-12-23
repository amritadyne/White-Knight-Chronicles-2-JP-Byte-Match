#include "wkc2_ref.h"

inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void* p, void* q) __asm__("fn_00bc39d0");
extern "C" void* fn_00c1bd10(void*);
struct Q_002d845c { Q_002d845c(void*) __asm__("fn_002da58c"); int x; };
struct T_002d845c { int a; int b; };
extern "C" Q_002d845c* fn_002d845c(T_002d845c* t, void* a) { Q_002d845c* q = 0; void* m = fn_00c1bd10(&t->b); if (m) q = new (m) Q_002d845c(a); return q; }
// as .fn_002d845c 002d845c
