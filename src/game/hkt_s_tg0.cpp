#include "wkc2.h"
#include "wkc2_xstring.h"
struct It_0103014c { void* sb; bool got; u16 val; };
struct Io; struct Tm { int p[4]; int mon, year, wday; };
struct Tg_0103014c { char p[8]; const u16* s; };
int gt_0103014c(It_0103014c& f, It_0103014c& l, u32 k, const u16* s) __asm__("fn_0102fb0c");
extern "C" It_0103014c fn_0103014c(const Tg_0103014c* t, It_0103014c f, It_0103014c l, Io& io, int& st, Tm* pt) {
  int n = gt_0103014c(f, l, 0, t->s); if (n < 0) st |= 2; else pt->wday = n >> 1;
  return f;
}
