#include "wkc2.h"
struct E { char a[256]; char b[64]; char c[64]; char d[49]; u8 on; }; struct S { char p[44]; void* m; char q[320]; char n[5][256]; char h[5][64]; char u[256]; char v[36864]; char w[2048]; char pad[2]; E e[5]; char r[2]; u8 k0, k1, k2; u16 a, b; char t[2396]; u16 c, z1, d; char t2[20]; u32 g; char t3[131]; u8 h0; u16 i; u8 j; }; extern "C" { int fn_00bc31f0(char*, const char*); void fn_006cd4f8(void*, char*, char*, char*, char*); }
extern "C" {
extern "C" void fn_00718f50(S* s, const char* t, const char* a, const char* b, const char* c, int i) { char* pa = s->e[i].a; fn_00bc31f0(pa, t); char* pb = s->e[i].b; fn_00bc31f0(pb, a); char* pc = s->e[i].c; fn_00bc31f0(pc, b); char* pd = s->e[i].d; fn_00bc31f0(pd, c); s->e[i].on = 1; fn_00bc31f0(s->h[i], pb); fn_006cd4f8(s->m, s->n[i], pa, pd, pc); }
}
