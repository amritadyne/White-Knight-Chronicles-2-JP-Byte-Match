// for: 1026e74
// flags: -O2
#include "wkc2.h"
#include "wkc2_xstring.h"
//BODY
// as ._ZN11Fl_@A7seekoffEiii @A
struct Mb { u32 a; u16 b, c; }; struct Fp { int o; Mb s; }; extern "C" const int bo_@A; extern "C" Fp fz_@A; extern "C" Mb mz_@A;
struct Ps { int o; Fp f; Mb s; Ps(int x) : o(x), f(fz_@A), s(mz_@A) {} Ps(Mb t, Fp p) : o(0), f(p), s(t) {} Fp pf() const { return f; } Mb sf() const { return s; } int of() const { return o; } operator int() const { return o; } };
struct Fi; struct Cvt; struct Sb_@A;
static inline int eof() { return -1; } static inline bool eq(const int& a, const int& b) { return a == b; }
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; virtual ~Fb(); Fb* dec() { Lk l(0); if (0 < m_4 && m_4 < (u32)-1) --m_4; return m_4 == 0 ? this : 0; } };
void op_del(void*) throw() __asm__("fn_00bada68");
struct Loi : Fb { char q[64]; };
struct Lo { Loi* p; ~Lo() throw() { if (p != 0) delete p->dec(); } void operator delete(void* q) { op_del(q); } };
struct Mx { u32 h; ~Mx() __asm__("fn_00bb6af4"); };
struct Sb_@A { virtual ~Sb_@A() { delete pl; } Mx mx; u8* gf; u8* pf; u8** igf; u8** ipf; u8* gn; u8* pn; u8** ign; u8** ipn; u8* ge; u8* pe; u8** ige; u8** ipe; Lo* pl; char q[4]; long long gc, pc; long long *igc, *ipc;
  u8* eback() const { return *igf; } u8* gptr() const { return *ign; } u8* egptr() const { return *ige; } void operator delete(void* q) { op_del(q); }
  void setg(u8* a, u8* b, u8* c) { *igf = a; *ign = b; *ige = c; } void setp(u8* a, u8* b) { *ipf = a; *ipn = a; *ipe = b; }
  void ini() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; ige = &ge; ipe = &pe; igc = &gc; ipc = &pc; setp(0, 0); setg(0, 0, 0); }
  void ini(u8** a, u8** b, u8** c, u8** d, u8** e, u8** f, long long* g, long long* h) { igf = a; ipf = d; ign = b; ipn = e; ige = c; ipe = f; igc = g; ipc = h; } };
struct Fi { char p[8]; u8* b; u8* b2; u8* n; u8* re; u8* we; char q[44]; long long rc; long long r2; long long wc; };
extern "C" Mb mi_@A; extern "C" int fclose_@A(Fi* f) __asm__("fn_00b9020c"); extern "C" int setvbuf_@A(Fi* f, char* b, int m, u32 n) __asm__("fn_00bbf420"); extern "C" int fseek_@A(Fi* f, @{int@|long@} o, int w) __asm__("fn_00b90958"); extern "C" int fgetpos_@A(Fi* f, Fp* p) __asm__("fn_00bbe6f0"); extern "C" int fsetpos_@A(Fi* f, const Fp* p) __asm__("fn_00bbec7c");
static inline void inb(Sb_@A* b) { b->ini(); }
struct Fl_@A : Sb_@A { Cvt* cv; u8 ch; bool wr; Mb st; bool cl; Fi* f; virtual ~Fl_@A(); bool endw() __asm__("fn_010264c0");
  void init(Fi* p, int w) { @{cl = w == 1; wr = false; Sb_@A::ini();@}//cl = w == 1; wr = false; ini();@|cl = w == 1; wr = false; Sb_@A* b = this; b->ini();@|Sb_@A* b = this; cl = w == 1; wr = false; b->ini();@|cl = w == 1; wr = false; inb(this);
  if (p != 0) { Sb_@A::ini(&p->b, &p->n, &p->re, &p->b, &p->n, &p->we, &p->rc, &p->wc); } f = p; st = mi_@A; cv = 0; }
  Fl_@A* close() { Fl_@A* a; if (f == 0) a = 0; else { a = endw() ? this : 0; if (fclose_@A(f) != 0) a = 0; init(0, 2); } return a; }
  Sb_@A* setbuf(u8* s, int n); Ps seekoff(int off, int way, int mode); Ps seekpos(Ps p, int mode); };
Ps Fl_@A::seekoff(int off, int way, int mode) { Fp p; @{if (gptr() < egptr() && &ch == gptr() && way == 1 && cv == 0) off -= (int)sizeof(u8);@|if (gptr() < egptr() && &ch == gptr() && way == 1 && cv == 0) off -= (long)sizeof(u8);@|if (gptr() < egptr() && &ch == gptr() && way == 1) if (cv == 0) off -= (int)sizeof(u8);@|if (gptr() < egptr() && gptr() == &ch && way == 1 && !cv) off -= (int)sizeof(u8);@|if (gptr() < egptr() && &ch == gptr() && way == 1 && cv == 0) off -= (long long)sizeof(u8);@|if (gptr() < egptr() && gptr() == &ch && way == 1 && cv == 0) { off -= (int)sizeof(u8); }@}
  if (f == 0 || !endw() || (off != 0 || way != 1) && fseek_@A(f, off, way) != 0 || fgetpos_@A(f, &p) != 0) return Ps(bo_@A);
  if (gptr() == &ch) setg(&ch, &ch + 1, &ch + 1);
  return Ps(st, p); }
