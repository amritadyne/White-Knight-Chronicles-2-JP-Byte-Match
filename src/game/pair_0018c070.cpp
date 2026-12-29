#include "wkc2.h"
struct E { char p[96]; char n[32]; }; extern "C" int fn_00bc2fc0(const char*, const char*);
extern "C" {
u32 fn_0018c070(void* s, E* e, int n, const char* t) { u32 i = -1; if (t && *t && n) { for (i = 0; n != i; i++) if (!fn_00bc2fc0(e[i].n, t)) return i; i = -1; } return i; }
}
