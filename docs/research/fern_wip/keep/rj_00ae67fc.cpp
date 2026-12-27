#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
extern "C" void stub_any();

typedef u32 sz_; extern "C" { bool fn_00bcde30(void*, u32, bool); void fn_00bc8190(void*); void fn_00bc8050(void*); void fn_00bc8060(void*); void fn_00bc8070(void*); void fn_00bc8080(void*); }
struct St { u32 al; union { char bf[16]; char* pt; }; sz_ n; sz_ rs; char* mp() { return 16 <= rs ? pt : bf; } void eos(sz_ k) { mp()[n = k] = 0; } void tidy(bool b) { if (!b) ; else if (16 <= rs) fn_00bc8190(pt); rs = 15; eos2(0); } void eos2(sz_ k) { mp()[n = k] = 0; }
 St& asg(sz_ k, char c) { if (fn_00bcde30(this, k, false)) { char* q = mp(); *q = c; eos(k); } return *this; } St(sz_ k, char c) { tidy(false); asg(k, c); } ~St() { tidy(true); } };
struct Ia { char c; Ia() { fn_00bc8050(this); } ~Ia() { fn_00bc8080(this); } }; struct Ib { char c; Ib() { fn_00bc8060(this); } ~Ib() { fn_00bc8070(this); } };
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
static u8 ia, ib; static u32 ss[7]; extern "C" char* stub_gz() { return (char*)&ia; }

void f(int a, int p) { if (a == 1) { if (p == 0xffff) { new (&ia) Ia; new (&ib) Ib; new (ss) St(1, 47); } } else if (a == 0) { if (p == 0xffff) { ((St*)ss)->~St(); ((Ib*)&ib)->~Ib(); ((Ia*)&ia)->~Ia(); } } }
// as ._Z1f 0