#include "wkc2.h"
extern "C" int fn_01057d28(void*); struct S { char p[124]; int st; char q[4932]; char n[4]; };
extern "C" {
extern "C" int fn_00128df8(S* s, char** r) { if (s->st) return -1; if (s->n[0] == 0) { int e = fn_01057d28(s->n); if (e != 0) return e; if (s->n[0] == 0) return e; } *r = s->n; return 0; }
}
