#include "wkc2.h"
extern "C" static inline bool st(u32& f) { if (f & 8) return false; f |= 16; return true; } struct Fl { u32 f; bool st2() { if (f & 8) return false; f |= 16; return true; } }; struct S { char p[336]; union { u32 f; Fl g; }; char q[16]; float n; }; extern "C" void fn_0012be08(S* s) { if (st(s->f)) s->n = 0; }
