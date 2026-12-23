#include "wkc2.h"
#include "wkc2_xstring.h"
struct Mb { void* a; u16 b, c; }; struct Fp { int o; Mb s; }; extern "C" const int bo_010285c0; extern "C" Fp fz_010285c0; extern "C" Mb mz_010285c0;
struct Ps { int o; Fp f; Mb s; Ps(int x) : o(x), f(fz_010285c0), s(mz_010285c0) {} Ps(Mb t, Fp p) : o(0), f(p), s(t) {} };
struct Fi; struct Cvt; struct Sb_010285c0;
static inline int eof() { return -1; } static inline bool eq(const int& a, const int& b) { return a == b; }
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; virtual ~Fb(); Fb* dec() { Lk l(0); if (m_4 > 0 && m_4 < (u32)-1) --m_4; return m_4 == 0 ? this : 0; } };
void op_del(void*) throw() __asm__("fn_00bada68");
struct Lo { Fb* p; ~Lo() throw() { if (p != 0) delete p->dec(); } void operator delete(void* q) { op_del(q); } };
struct Mx { u32 h; ~Mx() __asm__("fn_00bb6af4"); };
struct Sb_010285c0 { virtual ~Sb_010285c0() { delete pl; } Mx mx; u16* gf; u16* pf; u16** igf; u16** ipf; u16* gn; u16* pn; u16** ign; u16** ipn; u16* ge; u16* pe; u16** ige; u16** ipe; Lo* pl; char q[4]; long long gc, pc; long long *igc, *ipc;
  u16* eback() const { return *igf; } u16* gptr() const { return *ign; } u16* egptr() const { return *ige; } void operator delete(void* q) { op_del(q); }
  void setg(u16* a, u16* b, u16* c) { *igf = a; *ign = b; *ige = c; } void setp(u16* a, u16* b) { *ipf = a; *ipn = a; *ipe = b; }
  void ini() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; ige = &ge; ipe = &pe; igc = &gc; ipc = &pc; setp(0, 0); setg(0, 0, 0); }
  void ini(u16** a, u16** b, u16** c, u16** d, u16** e, u16** f, long long* g, long long* h) { igf = a; ipf = d; ign = b; ipn = e; ige = c; ipe = f; igc = g; ipc = h; } };
struct Fi { char p[8]; u16* b; u16* b2; u16* n; u16* re; u16* we; char q[44]; long long rc; long long r2; long long wc; };
extern "C" Mb mi_010285c0; extern "C" int fclose_010285c0(Fi* f) __asm__("fn_00b9020c"); extern "C" int setvbuf_010285c0(Fi* f, char* b, int m, u32 n) __asm__("fn_00bbf420"); extern "C" int fseek_010285c0(Fi* f, int o, int w) __asm__("fn_00b90958"); extern "C" int fgetpos_010285c0(Fi* f, Fp* p) __asm__("fn_00bbe6f0"); extern "C" int fsetpos_010285c0(Fi* f, const Fp* p) __asm__("fn_00bbec7c");
struct Fl_010285c0 : Sb_010285c0 { Cvt* cv; u16 ch; bool wr; Mb st; bool cl; Fi* f; virtual ~Fl_010285c0(); bool endw() __asm__("fn_010264c0");
  void init(Fi* p, int w) { cl = w == 1; wr = false; Sb_010285c0::ini();  f = p; st = mi_010285c0; cv = 0; }
  Fl_010285c0* close() { Fl_010285c0* a; if (f == 0) a = 0; else { a = endw() ? this : 0; if (fclose_010285c0(f) != 0) a = 0; init(0, 2); } return a; }
  Sb_010285c0* setbuf(u16* s, int n); Ps seekoff(int off, int way, int mode); Ps seekpos(Ps p, int mode); };
Sb_010285c0* Fl_010285c0::setbuf(u16* s, int n) { if (f == 0 || setvbuf_010285c0(f, (char*)s, s == 0 && n == 0 ? 2 : 0, n * sizeof(u16)) != 0) return 0; else { init(f, 1); return this; } }
