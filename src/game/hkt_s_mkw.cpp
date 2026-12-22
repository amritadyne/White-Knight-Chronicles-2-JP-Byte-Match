#include "wkc2.h"
#include "wkc2_xstring.h"
struct Mb { void* a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_0102b834(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44"); void* operator new[](unsigned int n) __asm__("fn_00bb31f0");
extern "C" u16* fn_0102b834(const char* p, u16*, void* const& c) {
  Mb s1; u32 cnt = fn_00b93984(p) + 1; u32 c1 = cnt; u32 wn; const char* p1 = p; int n; u16 w;
  for (wn = 0; 0 < c1; c1 -= n, p1 += n, ++wn) if ((n = m2w_0102b834(&w, p1, c1, &s1, c)) <= 0) break;
  ++wn; u16* q = new u16[wn]; u16* p2 = q; Mb s2;
  for (; 0 < wn; --wn, p += n, ++p2) if ((n = m2w_0102b834(p2, p, cnt, &s2, c)) <= 0) break;
  *p2 = 0; return q;
}
