#include "wkc2.h"
#include "wkc2_xstring.h"
struct Mb { void* a; u16 b, c; }; struct Fp { int o; Mb s; }; extern "C" const int bo_01024e20; extern "C" Fp fz_01024e20; extern "C" Mb mz_01024e20;
struct Ps { int o; Fp f; Mb s; Ps(int x) : o(x), f(fz_01024e20), s(mz_01024e20) {} Ps(Mb t, Fp p) : o(0), f(p), s(t) {} };
struct Fi; struct Cvt; struct Sb_01024e20;
static inline int eof() { return -1; } static inline bool eq(const int& a, const int& b) { return a == b; }
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; virtual ~Fb(); Fb* dec() { Lk l(0); if (m_4 > 0 && m_4 < (u32)-1) --m_4; return m_4 == 0 ? this : 0; } };
void op_del(void*) throw() __asm__("fn_00bada68");
struct Lo { Fb* p; ~Lo() throw() { if (p != 0) delete p->dec(); } void operator delete(void* q) { op_del(q); } };
struct Mx { u32 h; ~Mx() __asm__("fn_00bb6af4"); };
struct Sb_01024e20 { virtual ~Sb_01024e20() { delete pl; } Mx mx; u8* gf; u8* pf; u8** igf; u8** ipf; u8* gn; u8* pn; u8** ign; u8** ipn; u8* ge; u8* pe; u8** ige; u8** ipe; Lo* pl; char q[4]; long long gc, pc; long long *igc, *ipc;
  u8* eback() const { return *igf; } u8* gptr() const { return *ign; } u8* egptr() const { return *ige; } void operator delete(void* q) { op_del(q); }
  void setg(u8* a, u8* b, u8* c) { *igf = a; *ign = b; *ige = c; } void setp(u8* a, u8* b) { *ipf = a; *ipn = a; *ipe = b; }
  void ini() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; ige = &ge; ipe = &pe; igc = &gc; ipc = &pc; setp(0, 0); setg(0, 0, 0); }
  void ini(u8** a, u8** b, u8** c, u8** d, u8** e, u8** f, long long* g, long long* h) { igf = a; ipf = d; ign = b; ipn = e; ige = c; ipe = f; igc = g; ipc = h; } };
struct Fi { char p[8]; u8* b; u8* b2; u8* n; u8* re; u8* we; char q[44]; long long rc; long long r2; long long wc; };
extern "C" Mb mi_01024e20; extern "C" int fclose_01024e20(Fi* f) __asm__("fn_00b9020c"); extern "C" int setvbuf_01024e20(Fi* f, char* b, int m, u32 n) __asm__("fn_00bbf420"); extern "C" int fseek_01024e20(Fi* f, int o, int w) __asm__("fn_00b90958"); extern "C" int fgetpos_01024e20(Fi* f, Fp* p) __asm__("fn_00bbe6f0"); extern "C" int fsetpos_01024e20(Fi* f, const Fp* p) __asm__("fn_00bbec7c");
struct Fl_01024e20 : Sb_01024e20 { Cvt* cv; u8 ch; bool wr; Mb st; bool cl; Fi* f; virtual ~Fl_01024e20(); bool endw() __asm__("fn_010264c0");
  void init(Fi* p, int w) { cl = w == 1; wr = false; Sb_01024e20::ini(); if (p != 0) { Sb_01024e20::ini(&p->b, &p->n, &p->re, &p->b, &p->n, &p->we, &p->rc, &p->wc); } f = p; st = mi_01024e20; cv = 0; }
  Fl_01024e20* close() { Fl_01024e20* a; if (f == 0) a = 0; else { a = endw() ? this : 0; if (fclose_01024e20(f) != 0) a = 0; init(0, 2); } return a; }
  Sb_01024e20* setbuf(u8* s, int n); Ps seekoff(int off, int way, int mode); Ps seekpos(Ps p, int mode); };
Sb_01024e20* Fl_01024e20::setbuf(u8* s, int n) { if (f == 0 || setvbuf_01024e20(f, (char*)s, s == 0 && n == 0 ? 2 : 0, n * sizeof(u8)) != 0) return 0; else { init(f, 1); return this; } }
