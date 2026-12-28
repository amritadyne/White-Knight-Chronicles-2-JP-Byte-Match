import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n440; from n440 import *
def im(x,c):
  t=ov(x,c); t=t[:t.index('template <class E> int Fb%s<E>::v4('%x)]; w=c!='char'
  t=t.replace('#define XS_FILL\n','').replace('#include "wkc2_xstring.h"','#include "wkc2.h"')
  t=t.replace('struct Fc@ { virtual ~Fc@(); u32 r;'.replace('@',x),'struct Fc@ { virtual ~Fc@() {} u32 r; Fc@(u32 n = 0) : r(n) {} void inc() { Lk@ k(0); if (r < (u32)-1) ++r; }'.replace('@',x))
  assert 'void inc()' in t
  t=t.replace('template <class E> struct Cx@ {'.replace('@',x),('''struct Li@ { u32 z[@Z]; Li@(const char* q) __asm__("fn_00bb247c"); ~Li@() __asm__("fn_00bb0f00"); @T };
struct Id@ { sz i; operator sz(); };
extern int g_01552cd8; extern Id@ @ID; extern const Fc@* @SV;
inline Id@::operator sz() { if (i == 0) { Lk@ k(0); if (i == 0) i = ++g_01552cd8; } return i; }
extern "C" { Fc@* fn_00bb0b1c(const Lc@*, sz); void fn_00bb0aa8(Fc@*); extern const char @ST[]; @E }
struct Cb@ : Fc@ { Cb@(u32 n = 0) : Fc@(n) {} virtual ~Cb@(); virtual bool an() const; virtual int maxl() const; bool alw() const { return an(); } };
template <class E> struct Cx@ : Cb@ { @M Cx@(const Li@& i, sz n = 0) : Cb@(n) { init(i); } virtual ~Cx@(); void init(const Li@& i) { @I }
  static sz cat(const Fc@** p = 0) { if (p != 0 && *p == 0) *p = new Cx@<E>(Li@(@ST)); return 2; }''').replace('@Z','52').replace('@ID','g_0157f46c' if not w else 'g_01552ccc').replace('@SV','g_0157f468' if not w else 'g_0157f480').replace('@ST','g_0122dc10' if not w else 'g_0122dda8').replace('@E','' if not w else 'struct Cv@ { u32 a, b; }; u32 fn_00b95b68(); u32 fn_00b97b68();').replace('@M','' if not w else 'Cv@ v;').replace('@T','' if not w else 'Cv@ gc() const;').replace('@I','' if not w else 'v = i.gc();').replace('@',x))
  if w: t=t.replace('struct Li%s {'%x,'extern "C" { struct Cv@ { u32 a, b; }; u32 fn_00b95b68(); u32 fn_00b97b68(); }\nstruct Li@ {'.replace('@',x)).replace(' struct Cv@ { u32 a, b; }; u32 fn_00b95b68(); u32 fn_00b97b68(); }\nstruct Cb'.replace('@',x),' }\nstruct Cb').replace('Cv%s gc() const;'%x,'Cv@ gc() const { Cv@ c; c.a = fn_00b95b68(); c.b = fn_00b97b68(); return c; }'.replace('@',x))
  t=t.replace('virtual ~Fb%s()'%x,'void icv(Cx@<E>* p) { if (p->alw()) cvt = 0; else { cvt = p; Sb@<E>::init(); } } virtual void imbue(const Lc@& l); virtual ~Fb@()'.replace('@',x),1)
  t+='''struct bc@ { bc@() throw(); virtual ~bc@() throw(); };
template <class F> static inline F& uf@(const Lc@& c, Id@& id, const Fc@*& sv) {
  Lk@ l(0); const Fc@* ps = sv; sz i = id; const Fc@* pf = fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = ps; else if (F::cat(&ps) == (sz)-1) throw bc@(); else { pf = ps; sv = ps; ((Fc@*)pf)->inc(); fn_00bb0aa8((Fc@*)pf); }
  return *(F*)pf;
}
template <class E> void Fb@<E>::imbue(const Lc@& l) { icv(&uf@<Cx@<E> >(l, @ID, @SV)); }
template void Fb@<%s>::imbue(const Lc@&);
'''.replace('@ID','g_0157f46c' if not w else 'g_01552ccc').replace('@SV','g_0157f468' if not w else 'g_0157f480').replace('@',x)%c
  return t
if __name__=='__main__':
  for x,c,a,m in (('_01025020','char','01025020','c'),('_01027748','wchar_t','01027748','w')):
    s='_ZN11Fb%sI%sE5imbueERK11Lc%s'%(x,m,x); J=[(im(x,c),'b')]
    r=run(a,s,J,['-O2']); print(a,[(q[0],J[q[2]][1]) for q in r],r[0][1][:900] if r[0][0]>9000 else ''); open(S+'/w59%s.cpp'%m,'w').write(J[r[0][2]][0])
