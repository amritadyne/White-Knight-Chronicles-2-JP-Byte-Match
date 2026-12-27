#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct M2 {  s64 a; u64 b; s64 c; }; struct Iv { u64 z; M2 m; }; extern const Iv iv __asm__("lbl_011be250");
struct At {  int p; u32 r; char n[8]; };
struct T { u32 z0, mg;  const char* nm; u32 z1; M2 m; };
extern "C" { char* fn_00bcdd90(int); int fn_0105afe8(M2*, At*); }
extern "C" void fn_00ab6c68(T*);
extern "C" bool fn_00c5f3ac(T*);
extern "C" void fn_00ac7a50(char*, const char*, u32);
extern "C" void fn_00adea8c(const char*, ...);
void f(T* t, const char* n) { fn_00c5f3ac(t); t->nm = n; fn_00ab6c68(t); t->mg = 0x6d757478; At a; a.p = 2; a.n[0] = 0; a.r = 16; fn_00ac7a50(a.n, n, 8); t->m = iv.m; int r = fn_0105afe8(&t->m, &a); if (unlikely(r != 0)) fn_00adea8c("sys_lwmutex_create failed while creating mutex '%s': %d (%s)\n", t->nm, r, fn_00bcdd90(r)); }