# money_put::_Putmfld: narrow 0104f854, wide 01037b64
import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from kp import run
NA='0104f854'; WA='01037b64'
OPN='#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n#define XS_INS\n#define XS_FILLG 1\n#define XS_TIDY_CALL\n'
HN=r'''
typedef char E;
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; Fb(u32 r) : m_4(r) {} virtual ~Fb() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234");
  void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } Fb* dec() { Lk l(0); if (0 < m_4 && m_4 < (u32)-1) --m_4; return m_4 == 0 ? this : 0; } };
struct Lo { Fb* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() { if (p != 0) delete p->dec(); } };
struct Ios { char p[16]; u32 fl; int pr; int wd; char p2[8]; Lo* pl; u32 flags() const { return fl; } int width() const { return wd; } int width(int n) { int o = wd; wd = n; return o; } Lo getloc() const { return *pl; } };
struct Sb_A { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c);
  char p4[32]; E** ip; char p28[12]; E** ie;
  int pn() const { return *ip != 0 ? (int)(*ie - *ip) : 0; } E* pi() { return (*ip)++; }
  int sputc(E c) { return 0 < pn() ? ti(*pi() = c) : over(ti(c)); } static int ti(const E& c) { return (unsigned char)c; } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Oi_A { bool f; Sb_A* b; Oi_A& operator=(E c) { if (b == 0 || eqi(eof_(), b->sputc(c))) f = true; return *this; } Oi_A& operator*() { return *this; } Oi_A& operator++() { return *this; } Oi_A& operator++(int) { return *this; } };
struct Pt { char f[4]; };
struct Li { char x[144]; Li(const char* s) __asm__("fn_00bb247c"); ~Li() __asm__("fn_00bb0f00"); };
extern "C" void fn_00bb0aa8(const void* f);
extern "C" const Fb* fn_00bb0b1c(const void* l, u32 id);
struct Id { u32 id; operator u32() __asm__("fn_0102b618"); };
struct Mb_A : Fb { Mb_A(u32 r) : Fb(r) {} virtual ~Mb_A() {}
  virtual E ddp() const; virtual E dts() const; virtual Bs<char> dgr() const; virtual Bs<E> dcs() const; virtual Bs<E> dps() const; virtual Bs<E> dns() const; virtual int dfd() const; virtual Pt dpf() const; virtual Pt dnf() const;
  E dp() const { return ddp(); } E ts() const { return dts(); } Bs<char> gr() const { return dgr(); } Bs<E> cs() const { return dcs(); } Bs<E> ps() const { return dps(); } Bs<E> ns() const { return dns(); } int fd() const { return dfd(); } Pt pf() const { return dpf(); } Pt nf() const { return dnf(); } };
struct Mp_A : Mb_A { int x[8]; char m_40; int y[2]; void in(const Li& l) __asm__("fn_INIT"); Mp_A(u32 r, bool i) : Mb_A(r), m_40(i) { CTOR } virtual ~Mp_A() {} };
struct Fc_A : Mp_A { Fc_A(u32 r = 0) : Mp_A(r, false) {} virtual ~Fc_A() {} static u32 cat(const Fb** p) { if (p != 0 && *p == 0) *p = new Fc_A; return 4; } };
extern Id id_A; extern const Fb* ps_A;
extern "C" const Mb_A& uf1_A(const Lo& c) __asm__("fn_UF1");
static inline const Mb_A& uf0_A(const Lo& c) {
  Lk l(0); const Fb* ps = ps_A; u32 i = id_A; const Fb* pf = fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = ps; else if (Fc_A::cat(&ps) == (u32)-1) ; else { pf = ps; ps_A = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf); }
  return *(const Mb_A*)pf;
}
struct Mw_A { void* v; u32 r; void* cv;
  static Oi_A rep(Oi_A d, E c, u32 n) { for (; 0 < n; --n, ++d) *d = c; return d; }
  static Oi_A put(Oi_A d, ITP, u32 n) { for (; 0 < n; --n, ++d, ++p) *d = *p; return d; }
  Oi_A putm(Oi_A d, bool i, Ios& io, E fill, bool neg, Bs<E> v) const; };
Oi_A Mw_A::putm(Oi_A d, bool i, Ios& io, E fill, bool neg, Bs<E> v) const {
'''
BN=r'''  const Mb_A* p = 0;
  if (i) p = &uf1_A(io.getloc()); else p = &uf0_A(io.getloc());
  const E e0 = '0';
  u32 fd = p->fd();
  const Bs<char> g = p->gr();
  if (v.size() <= fd) v.insert(0, fd - v.size() + 1, e0);
  else if (*g.cstr() != 127 && '\0' < *g.cstr()) {
    const E ks = p->ts();
    const char* q = g.cstr();
    u32 o = v.size() - fd;
    while (*q != 127 && '\0' < *q && (u32)*q < o) {
      v.insert(o -= *q, 1, ks);
      if ('\0' < q[1]) ++q;
    }
  }
  Pt pt; Bs<E> sg;
  if (neg) { pt = p->nf(); sg.assign(p->ns(), 0, (u32)-1); } else { pt = p->pf(); sg.assign(p->ps(), 0, (u32)-1); }
  Bs<E> sy;
  if (io.flags() & 8) sy = p->cs();
  bool adj = false; u32 n = 0; u32 k;
  for (k = 0; k < 4; ++k) switch (pt.f[k]) {
    case '$': n += sy.size(); break;
    case '+': n += sg.size(); break;
    case 'v': n += v.size() + (0 < fd ? 1 : 0) + (v.size() <= fd ? fd - v.size() + 1 : 0); break;
    case ' ': ++n;
    case 'x': if (k != 3) adj = true;
  }
  n = io.width() <= 0 || (u32)io.width() <= n ? 0 : (u32)io.width() - n;
  u32 a = io.flags() & 0x1c0;
  if (a != 0x40 && (a != 0x100 || !adj)) { d = rep(d, fill, n); n = 0; }
  for (k = 0; k < 4; ++k) switch (pt.f[k]) {
    case '$': d = put(d, sy.IB, sy.size()); break;
    case '+': if (0 < sg.size()) d = put(d, sg.IB, 1); break;
    case 'v':
      if (fd == 0) d = put(d, v.IB, v.size());
      else if (v.size() <= fd) { *d++ = e0; *d++ = p->dp(); d = rep(d, e0, fd - v.size()); d = put(d, v.IB, v.size()); }
      else { d = put(d, v.IB, v.size() - fd); *d++ = p->dp(); d = put(d, v.IB + v.size() - fd, fd); }
      break;
    case ' ': *d++ = fill;
    case 'x': if (a == 0x100) { d = rep(d, fill, n); n = 0; }
  }
  if (1 < sg.size()) d = put(d, sg.IB + 1, sg.size() - 1);
  io.width(0);
  return rep(d, fill, n);
}
'''
YN='_ZNK4Mw_A4putmE4Oi_AbR3IosPcb2BsIcE'
def yn(a,e='c'): return '_ZNK11Mw_%s4putmE11Oi_%sbR3Ios%sb2BsI%sE'%(a,a,e,e)
def gen(opt=OPN,f=lambda t:t,h=HN,a=NA,ctor='Li l("C"); in(l);',init='0104a720',uf1='0104f618',ib='my()',itp='const E* p',pre='',b=None):
  t=f(h+pre+(b or BN)).replace('CTOR',ctor).replace('INIT',init).replace('UF1',uf1).replace('IB',ib).replace('ITP',itp)
  t=re.sub(r'_A(?![A-Z])','_'+a,t)
  return '#include "wkc2.h"\n#define Bs stub_Bs\n'+opt+'#include "wkc2_xstring.h"'+t+'// as .%s %s\n'%(yn(a).replace('2Bs','7stub_Bs'),a)
if __name__=='__main__':
  s=gen(); open(S+'/x9_%s.cpp'%NA,'w').write(s)
  r=run(NA,yn(NA).replace('2Bs','7stub_Bs'),[(s,'0')],['-O2']); print(r)
