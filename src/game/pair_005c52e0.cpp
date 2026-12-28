#include "wkc2.h"
struct E { char p[24]; u8 f; char r[11]; int nx; }; struct Ls { E e[80]; int h; u32 z; int n; E* first() { if (h < 0 || !n) return 0; return &e[h]; } E* nx(E* p) { if (p->nx < 0) return 0; return &e[p->nx]; } }; 
extern "C" {
extern "C" u32 fn_005c52e0(Ls* l, u8 m) { u32 r = 0; E* p = l->first(); while (true) { if (!p) return r; if (p->f & m) r++; p = l->nx(p); } }
}
