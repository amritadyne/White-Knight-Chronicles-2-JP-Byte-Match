#include "wkc2.h"
#include "wkc2_xstring.h"
struct It_0102e780 { void* sb; bool got; u16 val; };
struct Io; struct Tm { int p[4]; int mon, year, wday; };
int gi_0102e780(const void* t, It_0102e780& f, It_0102e780& l, int lo, int hi, int& v) __asm__("fn_0102dda8");
extern "C" It_0102e780 fn_0102e780(const void* t, It_0102e780 f, It_0102e780 l, Io& io, int& st, Tm* pt) {
  int y = 0; st = gi_0102e780(t, f, l, 0, 2035, y) | st; if ((st & 2) == 0) { if (1900 <= y) y -= 1900; else if (y <= 68) y += 100; pt->year = y; }
  return f;
}
