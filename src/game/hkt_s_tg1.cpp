#include "wkc2.h"
#include "wkc2_xstring.h"
struct It_01030078 { void* sb; bool got; u16 val; };
struct Io; struct Tm { int p[4]; int mon, year, wday; };
struct Tg_01030078 { char p[12]; const u16* s; };
int gt_01030078(It_01030078& f, It_01030078& l, u32 k, const u16* s) __asm__("fn_0102fb0c");
extern "C" It_01030078 fn_01030078(const Tg_01030078* t, It_01030078 f, It_01030078 l, Io& io, int& st, Tm* pt) {
  int n = gt_01030078(f, l, 0, t->s); if (n < 0) st |= 2; else pt->mon = n >> 1;
  return f;
}
