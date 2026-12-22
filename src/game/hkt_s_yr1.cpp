#include "wkc2.h"
#include "wkc2_xstring.h"
struct It_0104cb28 { void* sb; bool got; u8 val; };
struct Io; struct Tm { int p[4]; int mon, year, wday; };
int gi_0104cb28(const void* t, It_0104cb28& f, It_0104cb28& l, int lo, int hi, int& v) __asm__("fn_0104beb8");
extern "C" It_0104cb28 fn_0104cb28(const void* t, It_0104cb28 f, It_0104cb28 l, Io& io, int& st, Tm* pt) {
  int y = 0; st = gi_0104cb28(t, f, l, 0, 2035, y) | st; if ((st & 2) == 0) { if (1900 <= y) y -= 1900; else if (y <= 68) y += 100; pt->year = y; }
  return f;
}
