#include "wkc2.h"
struct T; struct Sy { char z[120]; T* m_120; };
extern "C" int fn_00a5265c(void*);
T* f(Sy* s) { T* t = s->m_120; if (!t) return 0; return fn_00a5265c(t) == 1 ? t : 0; }
// as ._Z1fP2Sy 00a526ac
