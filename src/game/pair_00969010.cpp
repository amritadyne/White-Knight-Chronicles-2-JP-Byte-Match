#include "wkc2.h"
extern "C" int strcmp(const char*, const char*) __asm__("fn_00bc97a0");
#define fn_00bc97a0(a, b) strcmp((const char*)(a), (const char*)(b))
struct E { char p[16]; char n[1208]; }; struct L { u32 z; E* e; int n; }; struct S { char p[36]; L* l; }; extern "C"  
extern "C" {
extern "C" E* fn_00969010(S* s, const char* k) { L* l = s->l; if (!l) return 0; int n = l->n; for (int i = 0; i < l->n; i++) { E* e = &l->e[i]; if (e && k && fn_00bc97a0(e->n, k) == 0) return e; } return 0; }
}
