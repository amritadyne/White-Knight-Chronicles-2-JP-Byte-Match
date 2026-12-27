#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct Kc { u8 b; u64 z[4]; };
struct T { u32 z[8];  int bs; };
extern "C" { static __attribute__((noinline)) u64 fn_00ae1a54(T* a0, u32 a1, u32 a2) { u64 r; stub_any(); __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); return r; } }
extern "C" { static __attribute__((noinline)) bool fn_00ae1ab4(T* a0, u32 a1, u32 a2) { bool r; stub_any(); __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); return r; } }
extern "C" { static __attribute__((noinline)) bool fn_00ae1b24(T* a0, u32 a1, u32 a2, u8* a3, u32 a4, u64* a5, u64* a6, u8* a7) { bool r; stub_any(); __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4), "r"(a5), "r"(a6), "r"(a7)); return r; } }
struct T_tw : T {};
int f(T* t, u32 a, u32 b, u64 o, u64 n) { T_tw* t_q = (T_tw*)t; u64 sz = fn_00ae1a54(t, a, b); if (unlikely(sz < o)) return 0; u64 e = o + n; if (unlikely(sz < e)) return 0; bool q = fn_00ae1ab4(t, a, b); if (q) return 1; Kc k; u64 x, y; u8 c; c = 1; k.b = q; u32 l = e / t->bs - (e % t->bs == 0); for (u32 i = o / t_q->bs; i <= l; i++) { if (!fn_00ae1b24(t_q, a, b, &k.b, i, &x, &y, &c)) return 0; if (c) return 0; } return 1; }