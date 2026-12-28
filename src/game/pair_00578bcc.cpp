#include "wkc2.h"
struct E { u16 id; u16 z; int k; char p[12]; void* o; char q[44]; u8 on; char r; u16 a; char t[4]; u32 b; char u[40]; int nx; }; template<class E, int N> struct Ls { E e[N]; int h; int t; int n; E* first() { if (h < 0 || !n) return 0; return &e[h]; } E* nx(E* p) { if (p->nx < 0) return 0; return &e[p->nx]; } }; template<class E, int N> struct Lu { E e[N]; int h; int t; int n; u32 first() { if (h < 0 || !n) return 0; return (u32)&e[h]; } u32 nx(E* p) { if (p->nx < 0) return 0; return (u32)&e[p->nx]; } }; typedef Lu<E, 256> L0; struct H { u32 z[2]; u16 k; }; 
extern "C" {
extern "C" E* fn_00578bcc(char* s, u32 k, u32 h) { L0* l = (L0*)(s + 236); u32 q = l->first(); while (true) { if (!q) return 0; E* p = (E*)q; if (k == p->k) { if (!h) return p; if (!p->on) return p; if (((H*)p->o)->k == ((H*)h)->k) return p; } q = l->nx(p); } }
}
