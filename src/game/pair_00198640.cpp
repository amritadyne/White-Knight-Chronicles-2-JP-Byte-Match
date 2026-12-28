#include "wkc2.h"
extern "C" struct E { char p[8]; char n[152]; }; struct S { char p[40]; E* e; int n; }; extern "C" int fn_0007c724(const char*, const char*); extern "C" { u32 fn_00198640(S* s, const char* k) { int r = -1; int i; if (__builtin_expect((k) != 0, 1)) { int n = s->n; E* e = s->e; for (i = 0; i != n; i++, e++) if (fn_0007c724(k, e->n) == 0) goto o; } i = -1; o: return i; } } 
