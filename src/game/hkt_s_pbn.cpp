#include "wkc2.h"
#include "wkc2_xstring.h"
struct Fi; struct Mb { void* a; u16 b, c; }; struct Cvt;
static inline int eof() { return -1; } static inline bool eq(const int& a, const int& b) { return a == b; } static inline int noteof(const int& c) { return c != -1 ? c : 0; } static inline int toi(const u8& c) { return c; } static inline u8 toc(const int& c) { return c; }
struct Sb_01024854 { void* v; char lk[4]; u8* gf; u8* pf; u8** igf; u8** ipf; u8* gn; u8* pn; u8** ign; u8** ipn; u8* ge; u8* pe; u8** ige; u8** ipe; char q[8]; long long gc, pc; long long *igc, *ipc;
  u8* eback() const { return *igf; } u8* gptr() const { return *ign; } u8* egptr() const { return *ige; }
  u8* gndec() { --*igc; --*ipc; return --*ign; } void setg(u8* a, u8* b, u8* c) { *igf = a; *ign = b; *ige = c; } };
struct Fl_01024854 : Sb_01024854 { Cvt* cv; u8 ch; Mb st; bool wr, cl; Fi* f; int pbf(int c); };
extern "C" int un_01024854(u8 c, Fi* f) __asm__("fn_00bbf984");
static inline bool ung(const u8& c, Fi* f) { return un_01024854(c, f) != -1; }
int Fl_01024854::pbf(int c) {
  if (gptr() != 0 && eback() < gptr() && (eq(eof(), c) || eq(toi(gptr()[-1]), c))) { gndec(); return noteof(c); }
  else if (f == 0 || eq(eof(), c)) return eof();
  else if (cv == 0 && ung(toc(c), f)) return c;
  else if (gptr() != &ch) { ch = toc(c); setg(&ch, &ch, &ch + 1); return c; }
  else return eof();
}
