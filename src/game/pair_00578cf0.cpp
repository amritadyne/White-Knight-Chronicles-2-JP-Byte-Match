#include "wkc2.h"
static inline bool bw_(bool x) { return x; }

struct E { u16 id; u16 z; int k; char p[12]; void* o; char q[44]; u8 on; char r; u16 a; char t[4]; u32 b; char u[40]; int nx;int h() { return k; } u32 g() { return b; } }; template<class E, int N> struct Ls { E e[N]; int h; int t; int n; E* first() { if (h < 0 || !n) return 0; return &e[h]; } E* nx(E* p) { if (p->nx < 0) return 0; return &e[p->nx]; } }; template<class E, int N> struct Lu { E e[N]; int h; int t; int n; u32 first() { if (h < 0 || !n) return 0; return (u32)&e[h]; } u32 nx(E* p) { if (bw_(p->nx < 0)) return 0; return (u32)&e[p->nx]; } }; typedef Lu<E, 256> L0; 
extern "C" {
E* fn_00578cf0(char* s, u32 k) { L0* l = (L0*)(s + 236); for (u32 q = l->first(); q;) { E* p = (E*)q; if (p->k == 12 && p->g() == k) return p; q = l->nx(p); } return 0; }
}
