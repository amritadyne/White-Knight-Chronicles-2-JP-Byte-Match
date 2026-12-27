#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct R { u32 z[4]; u16 a, b; char p[256]; char q[256]; };
extern "C" void fn_00ac7a50(char*, const char*, u32);
extern "C" int fn_00bcdd80(const char*, const char*, u32);
extern "C" void fn_00ac85a8(char*, char*);
struct R_tw : R {};
int f(const char* s, const R* r, char* o) { R_tw* r_q = (R_tw*)r; char b[256]; int i = 0; if (r->a) { i = r_q->a; if (fn_00bcdd80(s, r_q->p, r_q->a)) return 0; } if (s[i] != '/' && s[i]) return 0; fn_00ac7a50(b, r_q->q, 256); fn_00ac7a50(b + r->b, s + r->a, 256 - r->b); fn_00ac85a8(b, o); return 1; }