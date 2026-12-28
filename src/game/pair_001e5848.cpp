#include "wkc2.h"
struct S1 { char p[36]; void* a36; char q[36]; void* a76; char r[180]; void* a260; }; struct S0 { u32 z[2]; S1* s; }; struct G { char p[60]; char* a60; char r[44]; S0* o; S1* get() { return o ? o->s : 0; } }; extern "C" extern G* g_001e5848_0; struct V { u32 a, b; }; struct E { char p[16]; float a, b, c, d; char q[12]; }; struct H { char p[6236]; E e[25]; char q[20]; u8 k; char r[1855]; int on; }; extern "C" float fn_00041b94(V*);
extern "C" {
extern "C" int fn_001e5848(V* s, int n) { if (n > 2) { H* h = (H*)g_001e5848_0->a60; if (h->on && h->k < 8) { E* e = &h->e[h->k]; e->a = fn_00041b94(s++); e->b = fn_00041b94(s++); e->c = fn_00041b94(s++); if (n != 3) e->d = fn_00041b94(s) * 0.0174532924f; return 0; } } return 1; }
}
