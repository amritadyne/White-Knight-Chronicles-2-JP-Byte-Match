#include "wkc2.h"
inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; } struct M { u32 t[16]; void clr() { t[0] = 0; t[1] = 0; t[2] = 0; t[3] = 0; t[4] = 0; t[5] = 0; t[6] = 0; t[7] = 0; t[8] = 0; t[9] = 0; t[10] = 0; t[11] = 0; t[12] = 0; t[13] = 0; t[14] = 0; t[15] = 0; } M() { clr(); } }; struct S { char p[96]; int n; M* a; M* b; };
extern "C" {
extern "C" void fn_00968144(S* s) { M* a = s->a; M* b = s->b; for (int i = 0; i < s->n; i++, a++, b++) { new (a) M; new (b) M; } }
}
