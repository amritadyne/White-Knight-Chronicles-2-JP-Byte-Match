#include "wkc2.h"
struct Q { char p[16]; u32 k; }; struct O { char* b; }; struct E { O* o; int i; Q* g() { return (Q*)(o->b + i); } }; struct L { E* p; int n; }; struct S { char q[16]; L l; }; extern "C" u16 fn_00bcbda0(u32); 
extern "C" int fn_0093aa68(S* s, u16 k) { L* l = &s->l; int i; for (i = 0; i < l->n; i++) if (fn_00bcbda0(l->p[i].g()->k) == k) break; return i; }
