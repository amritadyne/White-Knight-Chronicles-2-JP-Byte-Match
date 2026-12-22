#include "wkc2.h"
#include "wkc2_xstring.h"
struct Fi; struct Mb { void* a; u16 b, c; }; struct Cvt;
static inline int eof() { return -1; } static inline bool eq(const int& a, const int& b) { return a == b; } static inline int noteof(const int& c) { return c != -1 ? c : 0; } static inline int toi(const u16& c) { return c; } static inline u16 toc(const int& c) { return c; }
struct Sb_01028004 { void* v; char lk[4]; u16* gf; u16* pf; u16** igf; u16** ipf; u16* gn; u16* pn; u16** ign; u16** ipn; u16* ge; u16* pe; u16** ige; u16** ipe; char q[8]; long long gc, pc; long long *igc, *ipc;
  u16* eback() const { return *igf; } u16* gptr() const { return *ign; } u16* egptr() const { return *ige; }
  u16* gndec() { --*igc; --*ipc; return --*ign; } void setg(u16* a, u16* b, u16* c) { *igf = a; *ign = b; *ige = c; } };
struct Fl_01028004 : Sb_01028004 { Cvt* cv; u16 ch; Mb st; bool wr, cl; Fi* f; int pbf(int c); };
extern "C" int un_01028004(u16 c, Fi* f) __asm__("fn_00bbfa64");
static inline bool ung(const u16& c, Fi* f) { return un_01028004(c, f) != -1; }
int Fl_01028004::pbf(int c) {
  if (gptr() != 0 && eback() < gptr() && (eq(eof(), c) || eq(toi(gptr()[-1]), c))) { gndec(); return noteof(c); }
  else if (f == 0 || eq(eof(), c)) return eof();
  else if (cv == 0 && ung(toc(c), f)) return c;
  else if (gptr() != &ch) { ch = toc(c); setg(&ch, &ch, &ch + 1); return c; }
  else return eof();
}
