#include "wkc2.h"
struct E { char p[16]; u8 k; char q[5]; u16 id; char r[24]; int nx; u16 g() { return id; } }; template<class E, int N> struct Ls { E e[N]; int h; int t; int n; E* first() { if (h < 0 || !n) return 0; return &e[h]; } E* nx(E* p) { if (p->nx < 0) return 0; return &e[p->nx]; } }; template<class E, int N> struct Lu { E e[N]; int h; int t; int n; u32 first() { if (h < 0 || !n) return 0; return (u32)&e[h]; } u32 nx(E* p) { if (p->nx < 0) return 0; return (u32)&e[p->nx]; } }; typedef Lu<E, 128> L0; 
extern "C" {
extern "C" int fn_005b39e0(const L0* l_, u16 k) { L0* l = (L0*)l_; u32 q = l->first(); while (true) { if (!q) return 0; E* p = (E*)q; if (p->k == 24 && p->g() == k) return 1; q = l->nx(p); } }
}
