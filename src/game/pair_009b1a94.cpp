#include "wkc2.h"
struct E { char p[268]; int nx; }; struct Ls { E e[10]; int h; u32 z; int n; bool empty() { return h < 0 || !n; } E* first() { if (h < 0 || !n) return 0; return &e[h]; } E* nx(E* p) { if (p->nx < 0) return 0; return &e[p->nx]; } }; 
extern "C" {
extern "C" u32 fn_009b1a94(Ls* l, E** o) { u32 i = 0; E* p = l->first(); while (true) { if (!p) return i; o[i] = p; i++; p = l->nx(p); } }
}
