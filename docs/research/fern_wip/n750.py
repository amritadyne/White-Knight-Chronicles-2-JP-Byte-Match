"num_put<u16>::_Iput 0103c018"
import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); from n740 import *
LO5=LOC.replace('unlock_(int n) throw()','unlock_(int n)')
O0='#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n'
SY='_ZNK11Np_0103c0184iputE11Oi_0103c018R3IostPcj'
def mk2(o=O0,f=None):
  t='#include "wkc2.h"\n'+o+'#include "wkc2_xstring.h"\ntypedef u16 E;\n'+LO5+OS+'''struct Pf_A : Fb { virtual E dp() const; virtual E ts() const; virtual Bs<char> gr() const; virtual Bs<E> fn() const; virtual Bs<E> tn() const; };
extern const Pf_A& uf_A(const Lo& l) __asm__("fn_01039114");
extern "C" const char* mchr_A(const char* p, int c, u32 n) @T__asm__("fn_00b90d7c");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_A(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_A(&w, &c, 1, &s, cv); return w; }
struct Np_A { void* v; u32 r; void* cv;
  static Oi_A rep(Oi_A d, E c, u32 n) { for (; 0 < n; --n, ++d) *d = c; return d; }
  Oi_A putc(Oi_A d, const char* p, u32 n) const { for (; 0 < n; --n, ++d, ++p) *d = mk(*p, cv); return d; }
  Oi_A putg(Oi_A d, const char* p, u32 n, E k) const {
    for (; ; ++p, --n) {
      const char* e = mchr_A(p, ',', n);
      u32 c = e != 0 ? e - p : n;
      d = putc(d, p, c);
      p += c;
      n -= c;
      if (n == 0) break;
      if (k != (E)0) d = rep(d, k, 1);
    }
    return d;
  }
  Oi_A iput(Oi_A d, Ios& io, E c, char* b, u32 n) const; };
Oi_A Np_A::iput(Oi_A d, Ios& io, E c, char* b, u32 n) const {
  const Pf_A& p = uf_A(io.getloc());
  const Bs<char> g = p.gr();
  u32 x = *b == '+' || *b == '-' ? 1 : *b == '0' && (b[1] == 'x' || b[1] == 'X') ? 2 : 0;
  if (*g.cstr() != 127 && '\\0' < *g.cstr()) {
    const char* q = g.cstr();
    u32 o = n;
    while (*q != 127 && '\\0' < *q && (u32)*q < o - x) {
      o -= *q;
      fn_00b9148c(&b[o + 1], &b[o], n + 1 - o);
      b[o] = ',';
      ++n;
      if ('\\0' < q[1]) ++q;
    }
  }
  u32 z;
  z = io.width() <= 0 || (u32)io.width() <= n ? 0 : (u32)io.width() - n;
  u32 a = io.flags() & 0x1c0;
  if (a != 0x40 && a != 0x100) { d = rep(d, c, z); z = 0; }
  else if (a == 0x100) { d = putc(d, b, x); b += x; n -= x; d = rep(d, c, z); z = 0; }
  d = putg(d, b, n, p.ts());
  io.width(0);
  return rep(d, c, z);
}
// as .%s 0103c018
'''%SY
  if f: t=f(t)
  return t.replace('@T','').replace('_A','_0103c018')
if __name__=='__main__':
  def I(a,b): return lambda t: t.replace(a,b)
  F={'0':None,'5':lambda t: t.replace('@T','throw() ').replace('const Bs<char> g','Bs<char> g'),'6':lambda t: t.replace('@T','throw() ').replace('*g.cstr()','*g.my()').replace('const char* q = g.cstr','const char* q = g.my').replace('const Bs<char> g','Bs<char> g'),'7':lambda t: t.replace('@T','throw() ').replace('g.cstr()','((const Bs<char>&)g).my()').replace('const Bs<char> g','Bs<char> g'),'1':I('d = rep(d, k, 1);','*d++ = k;'),'2':I('@T','throw() '),'3':I('const Bs<char> g','Bs<char> g'),'4':I('e != 0 ? e - p : n','e == 0 ? n : e - p')}
  J=[]
  for on,o in {'0':O0+'#define XS_DTJ\n#define XS_TIDY_CALL\n','2':O0+'#define XS_DTK\n#define XS_TIDY_CALL\n'}.items():
    for k,f in F.items(): J.append((mk2(o,f),on+k))
  r=shape('0103c018',SY,J,['-O2']); print([x[:2] for x in r],r[-1]); open(S+'/np_0103c018.cpp','w').write(J[r[0][2]][0]); print(run('0103c018',SY,J,['-O2'])[:2])
