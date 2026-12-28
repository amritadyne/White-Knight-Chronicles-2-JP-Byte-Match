"num_get<u16>::_Getifld 0103d110"
import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); from n740 import *; import n670
A='0103d110'; SY='_ZNK11Ng_0103d1107getifldEPcR11Ii_0103d110S2_jRK2Lo'
LO5=LOC.replace('unlock_(int n) throw()','unlock_(int n)')
I0=n670.IT['u16']; ii=I0.index('  Ii_A& operator++')
EQX='''  bool eqx(const Ii_A& r) const { if (!got) peekx(); if (!r.got) r.peekx(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0); }
  E peekx() const __asm__("fn_0102b3c0");
'''
IT=I0[:ii]+n670.EQ+EQX+I0[ii:]
def mk4(o,f=lambda t:t,pad=0):
  t='#include "wkc2.h"\n'+o+'#include "wkc2_xstring.h"\ntypedef u16 E;\n'+LO5+IT+'''
struct Pf_A : Fb { virtual E dp() const; virtual E ts() const; virtual Bs<char> gr() const; virtual Bs<E> fn() const; virtual Bs<E> tn() const; };
extern const Pf_A& uf_A(const Lo& l) __asm__("fn_01039114");
extern "C" const void* mchr_A(const char* p, int c, u32 n) @T__asm__("fn_00b90d7c");
struct Mb { u32 a; u16 b, c; @MC };
struct Cv { void* a; void* b; };
extern "C" int m2w_A(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
extern "C" int w2m_A(char* c, u16 w, Mb* st, @CA) __asm__("fn_00b97bdc");
static inline u16 mk(char c, const Cv& cv) { u16 w = 0; Mb s@SI; m2w_A(&w, &c, 1, &s, cv.a); return w; }
static inline char mb(u16 w, const Cv& cv) { char c = 0; Mb s@SI; w2m_A(&c, w, &s, @CB); return c; }
struct Ng_A { void* v; u32 r; Cv cv; int getifld(char* a, Ii_A& f, Ii_A& l, u32 fl, const Lo& lo) const; };
int Ng_A::getifld(char* a, Ii_A& f, Ii_A& l, u32 fl, const Lo& lo) const {
  const Pf_A& pf = uf_A(lo);
  const Bs<char> g = pf.gr();
  const E ks = pf.ts();
  const E e0 = mk('0', cv);
  char* p = a;
  if (f.eq(l)) ;
  else if (*f == mk('+', cv)) *p++ = '+', ++f;
  else if (*f == mk('-', cv)) *p++ = '-', ++f;
  fl &= 0xe00;
  int base = fl == 0x400 ? 8 : fl == 0x800 ? 16 : fl == 0 ? 0 : 10;
  bool sd = false;
  bool nz = false;
  if (!f.eqx(l) && *f == e0) {
    sd = true, ++f;
    if (!f.eqx(l) && (*f == mk('x', cv) || *f == mk('X', cv)) && (base == 0 || base == 16)) base = 16, sd = false, ++f;
    else if (base == 0) base = 8;
  }
  int dl = base == 0 || base == 10 ? 10 : base == 8 ? 8 : 22;
  Bs<char> gs((u32)1, (char)sd);
  u32 gi = 0;
  for (char* const e = &a[31]; !f.eqx(l); ++f)
    if (mchr_A("0123456789abcdefABCDEF", *p = mb(*f, cv), dl) != 0) {
      if ((nz || *p != '0') && p < e) ++p, nz = true;
      sd = true;
      if (gs.at(gi) != 127) ++gs.at(gi);
    } else if (gs.at(gi) == '\\0' || ks == (E)0 || *f != ks) break;
    else { gs.appendi((u32)1, '\\0'); ++gi; }
  if (gi == 0) ;
  else if ('\\0' < gs.at(gi)) ++gi;
  else sd = false;
  for (const char* q = g.cstr(); sd && 0 < gi; )
    if (*q == 127) break;
    else if ((0 < --gi && *q != gs.at(gi)) || (0 == gi && *q < gs.at(gi))) sd = false;
    else if ('\\0' < q[1]) ++q;
  if (sd && !nz) *p++ = '0';
  else if (!sd) p = a;
  *p = '\\0';
  return base;
}
// as .%s 0103d110
'''%SY
  t=f(t)
  for a,b in (('@T','throw() '),('@MC','Mb() { a = 0; b = 0; c = 0; }'),('@SI',''),('@CA','u32 a, u32 b'),('@CB','(u32)cv.a, (u32)cv.b')): t=t.replace(a,b)
  return t.replace('_A','_'+A)
OO='#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n#define XS_FILLG 1\n'
OP={'0':OO+'#define XS_TIDY_CALL\n','1':OO+'#define XS_DTJ\n#define XS_TIDY_CALL\n','2':OO+'#define XS_DTIN\n#define XS_ERASED\n'}
if __name__=='__main__':
  J=[]
  R=lambda a,b: (lambda t: t.replace(a,b))
  F={'0':lambda t:t,'1':R('eqx(','eq('),'2':R('Bs<char> gs','Bs<char> gs')}
  for on,o in OP.items():
    for k,f in F.items(): J.append((mk4(o,f),on+k))
  r=shape(A,SY,J,['-O2']); print([x[:2] for x in r],r[-1]); open(S+'/ng_%s.cpp'%A,'w').write(J[r[0][2]][0])
