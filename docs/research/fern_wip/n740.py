"num_put<u16>::do_put(bool) 0103b7fc"
import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); from kp import run; from sh import shape; import bat
LOC='''void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) throw() __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
struct Fb { u32 m_4; virtual ~Fb(); void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } };
struct Lo { Fb* p; Lo(const Lo& r) throw() : p(r.p) { p->inc(); } ~Lo() throw() __asm__("fn_0102b6a4"); };
struct Ios { char p[16]; u32 fl; int pr; int wd; char p2[8]; Lo* pl; u32 flags() const { return fl; } int width() const { return wd; } int width(int n) { int o = wd; wd = n; return o; } Lo getloc() const { return *pl; } };
'''
OS='''struct Sb_A { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c);
  char p4[32]; E** ip; char p28[12]; E** ie;
  int pn() const { return *ip != 0 ? (int)(*ie - *ip) : 0; } E* pi() { return (*ip)++; }
  int sputc(E c) { return 0 < pn() ? ti(*pi() = c) : over(ti(c)); } static int ti(const E& c) { return c; } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Oi_A { bool f; Sb_A* b; Oi_A& operator=(E c) { if (b == 0 || eqi(eof_(), b->sputc(c))) f = true; return *this; } Oi_A& operator*() { return *this; } Oi_A& operator++() { return *this; } Oi_A& operator++(int) { return *this; } };
'''
sy='_ZNK11Np_0103b7fc6do_putE11Oi_0103b7fcR3Iostb'
def mk(o,LO=LOC,OS=OS,rep=0,put=0,exp='z = io.width() <= 0 || (u32)io.width() <= s.size() ? 0 : (u32)io.width() - s.size();',s1='if (v) s = p.tn(); else s = p.fn();',h='#include "wkc2_xstring.h"',eqs='u32 z; '):
  R={0:'for (; 0 < n; --n, ++d) *d = c; return d;',1:'for (; 0 < n; --n) *d++ = c; return d;'}[rep]
  P={0:'for (; 0 < n; --n, ++d, ++p) *d = *p; return d;',1:'for (; 0 < n; --n) *d++ = *p++; return d;'}[put]
  t='#include "wkc2.h"\n'+o+h+'\ntypedef u16 E;\n'+LO+OS+'''struct Pf_A : Fb { virtual E dp(); virtual E ts(); virtual Bs<char> gr(); virtual Bs<E> fn() const; virtual Bs<E> tn() const; };
extern const Pf_A& uf_A(const Lo& l) __asm__("fn_01039114");
struct Np_A { virtual void w0(); virtual void w1(); virtual Oi_A do_put(Oi_A d, Ios& io, E c, long v) const; Oi_A do_put(Oi_A d, Ios& io, E c, bool v) const;
  static Oi_A rep(Oi_A d, E c, u32 n) { %s }
  static Oi_A put(Oi_A d, const E* p, u32 n) { %s } };
Oi_A Np_A::do_put(Oi_A d, Ios& io, E c, bool v) const {
  if (!(io.flags() & 0x4000)) return do_put(d, io, c, (long)v);
  const Pf_A& p = uf_A(io.getloc());
  Bs<E> s; %s
  %s%s
  if ((io.flags() & 0x1c0) != 0x40) { d = rep(d, c, z); z = 0; }
  d = put(d, s.cstr(), s.size());
  io.width(0);
  return rep(d, c, z);
}
// as .%s 0103b7fc
'''%(R,P,s1,eqs,exp,sy)
  return t.replace('_A','_0103b7fc')
if __name__=='__main__':
  J=[]
  for on,o in {'0':'#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n#define XS_TIDY_CALL\n','1':'#define XS_MY2\n#define XS_EQ\n#define XS_TIDY_CALL\n','2':'#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n'}.items():
   for r,p in itertools.product((0,1),(0,1)): J.append((mk(o,rep=r,put=p),on+str(r)+str(p)))
  r=shape('0103b7fc',sy,J,['-O2']); print([x[:2] for x in r],r[-1]); open(S+'/np_0103b7fc.cpp','w').write(J[r[0][2]][0]); print(run('0103b7fc',sy,J,['-O2'])[:2])
