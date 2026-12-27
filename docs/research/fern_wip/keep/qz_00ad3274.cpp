#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct T; struct Op; struct I { u64 z[5]; }; struct Bf { char s[256]; s64 x, y; };
extern "C" void fn_00ac7a50(char*, const char*, u32);
extern "C" { static __attribute__((noinline)) Op* fn_00ad30cc(T* a0, I* a1, const char* a2, void* a3) { Op* r; stub_any(); __asm__("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3)); return r; } }
extern "C" int fn_00aca6b4(Op*, int);
extern "C" bool fn_00ab8848(void*, const char*, s64, s64);
int f(T* t, void* at, volatile char* p_c, s64 x, s64 y) { const char* p = (const char*)p_c; if (unlikely(*p == 0)) return 0; Bf b; fn_00ac7a50(b.s, p, 256); b.x = x; b.y = y; I i = {0}; if (unlikely(fn_00aca6b4(fn_00ad30cc(t, &i, b.s, at), 0) != 0)) return 0; return fn_00ab8848(at, b.s, b.x, b.y); }