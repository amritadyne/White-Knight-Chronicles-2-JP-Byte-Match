"num_get<u16>::do_get(bool) 0103f628"
import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); from n740 import *; import n670
LO5=LOC.replace('unlock_(int n) throw()','unlock_(int n)')
A='0103f628'; SY='_ZNK11Ng_0103f6286do_getE11Ii_0103f628S0_R3IosRiRb'
APP='''  XS_AI Bs& operator+=(const Bs& s) { u32 n = s.size(); if (@C) ((Xb*)this)->xlen(); u32 k; if (0 < n && grow(k = m_n + n)) { T::cpy(my() + m_n, s.my(), n); eos(k); } return *this; }
  Bs& operator+=(E c) { return appendi(1, c); }
'''
def hd(c): 
  h=open('include/wkc2_xstring.h').read(); a='#ifdef XS_FILLG'; assert a in h; return h.replace(a,APP.replace('@C',c)+a,1)
I0=n670.IT['u16']; ii=I0.index('  Ii_A& operator++'); IT=I0[:ii]+n670.EQ+I0[ii:]
def mk3(o,cond='n == (u32)-1 || (u32)-1 - m_n <= n',LO=LO5,f=lambda t:t,s0='Bs<E> s(1, 0); s += p.fn(); s += (E)0; s += p.tn();',thr='',it=IT):
  t='#include "wkc2.h"\n'+o+hd(cond)+'\ntypedef u16 E;\n'+LO+it+'''
struct Pf_A : Fb { virtual E dp() const; virtual E ts() const; virtual Bs<char> gr() const; virtual Bs<E> fn() const; virtual Bs<E> tn() const; };
extern const Pf_A& uf_A(const Lo& l) __asm__("fn_01039114");
int gl_A(Ii_A& f, Ii_A& l, u32 nf, const E* p) __asm__("fn_0102fb0c");
extern "C" unsigned long stou_A(const char* s, char** e, int base, int* err) @T__asm__("fn_00b966a4");
struct Ng_A { void* v; u32 r; void* cv; int gi(char* a, Ii_A& f, Ii_A& l, u32 fl, const Lo& lo) const __asm__("fn_0103d110"); Ii_A do_get(Ii_A f, Ii_A l, Ios& io, int& st, bool& v) const; };
Ii_A Ng_A::do_get(Ii_A f, Ii_A l, Ios& io, int& st, bool& v) const {
  int an = -1;
  if (io.flags() & 0x4000) {
    const Pf_A& p = uf_A(io.getloc());
    %s
    an = gl_A(f, l, 2, s.cstr());
  } else {
    char ac[32]; char* ep; int er = 0;
    unsigned long x = stou_A(ac, &ep, gi(ac, f, l, io.flags(), io.getloc()), &er);
    if (ep != ac && er == 0 && x <= 1) an = x;
  }
  if (f.eq(l)) st |= 1;
  if (an < 0) st |= 2; else v = an != 0;
  return f;
}
// as .%s 0103f628
'''%(s0,SY)
  return f(t.replace('@T',thr)).replace('_A','_'+A)
OO='#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n#define XS_FILLG 1\n#define XS_TIDY_CALL\n'
if __name__=='__main__':
  J=[]
  for c,co in {'0':'n == (u32)-1 || (u32)-1 - m_n <= n','1':'(u32)-1 - m_n <= n','2':'(u32)-1 - m_n <= n || m_n + n < m_n'}.items():
   for l,lo in {'0':LO5,'1':LOC}.items():
    for u in ('unsigned long x','u32 x'):
     for th in ('','throw() '): J.append((mk3(OO,co,lo,lambda t:t.replace('unsigned long x',u),thr=th),c+l+u[0]+th[:1]))
  r=shape(A,SY,J,['-O2']); print([x[:2] for x in r],r[-1]); open(S+'/ng_%s.cpp'%A,'w').write(J[r[0][2]][0]); print(run(A,SY,J,['-O2'])[:2])
