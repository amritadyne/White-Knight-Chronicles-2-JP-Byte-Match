#include "wkc2_ref.h"

inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void* p, void* q) __asm__("fn_00bc39d0");
extern "C" void* fn_00034a8c(void*);
struct Q { Q(int) __asm__("fn_005458ac"); int x; };
struct T { char p[152]; Q* q; };
extern "C" void fn_003c7ca4(T* t) { t->q = new (fn_00034a8c(t)) Q(76 << 16); }
// as .fn_003c7ca4 003c7ca4
