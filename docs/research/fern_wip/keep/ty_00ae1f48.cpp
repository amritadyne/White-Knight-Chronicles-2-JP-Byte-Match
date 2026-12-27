#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct K { u8 b[16]; }; struct T { u32 z[6];  int es;  u32 n; u32 z1[6]; u8 z2; bool srt; };
extern "C" { void* fn_00bcdd60(const void*, const void*, u32, u32, int (*)(const void*, const void*)); int fn_00bcdc70(const void*, const void*, u32); }
extern "C" int fn_00ae2110(const void*, const void*);
typedef char* P;
P f(T* t, P p, const K* k) { P r; if (unlikely(p == 0)) r = 0; else if (t->srt) { K xx[2]; K& x = xx[0]; x = *k; r = (P)fn_00bcdd60(&x, (void*)p, t->n, t->es, fn_00ae2110); } else { u32 n = t->n; P q = p; for (u32 i = 0; i != n; i++) { r = q; if (fn_00bcdc70((void*)r, k, 16) == 0) goto end; q = r + t->es; } r = 0; } end: return r; }