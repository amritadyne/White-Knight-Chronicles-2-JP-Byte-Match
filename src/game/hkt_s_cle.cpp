#include "wkc2.h"
#include "wkc2_xstring.h"
struct Mb { void* a; u16 b, c; }; struct Cw { u32 a; int b; };
extern "C" int m2w_01027614(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
extern "C" int cvt_01027614(char* s, u16 c, Mb* st, void* a, u32 b) __asm__("fn_00b97bdc");
static inline int wc(char* s, u16 c, Mb* st, const Cw* p) { return cvt_01027614(s, c, st, (void*)p->a, p->b); }
struct Cc_01027614 { void* v; u32 r; Cw cv; void* gc() const { return (void*)cv.a; } };
extern "C" int fn_01027614(const Cc_01027614* t, const Mb& st, const char* f1, const char* l1, u32 k) {
  int i; Mb s; s = st;
  const char* p = f1; for (i = 0; i != k && p != l1; ) {
#define f1 p
 int n; u16 ch; switch (n = m2w_01027614(&ch, f1, l1 - f1, &s, (void*)t->cv.a)) {
    case -2: return i; case -1: return i;
    case 0: if (ch == 0) n = fn_00b93984(f1) + 1;
    default: f1 += n; ++i; } }
  return i; }
