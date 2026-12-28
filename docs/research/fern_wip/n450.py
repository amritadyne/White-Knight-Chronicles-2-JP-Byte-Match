import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
def ios(x,c,o=()):
  w=c!='char'
  t='''#include "wkc2.h"
typedef __SIZE_TYPE__ sz;
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); }
void operator delete(void*) throw() __asm__("fn_00bada68");
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk@ { int k; Lk@(int i) : k(i) { fn_00b97664(i); } ~Lk@() { fn_00b975e8(k); } };
struct Fc@ { virtual ~Fc@() {} u32 r; Fc@(u32 n = 0) : r(n) {} void inc() { Lk@ k(0); if (r < (u32)-1) ++r; }
  Fc@* dec() { Lk@ k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lc@ { Fc@* p; Lc@(const Lc@& o) : p(o.p) { p->inc(); } ~Lc@() { if (p != 0) delete p->dec(); } };
struct Li@ { u32 z[36]; Li@(const char* q) __asm__("fn_00bb247c"); ~Li@() __asm__("fn_00bb0f00"); };
struct Id@ { sz i; operator sz(); };
extern int g_01552cd8; extern Id@ @ID; extern const Fc@* @SV;
inline Id@::operator sz() { if (i == 0) { Lk@ k(0); if (i == 0) i = ++g_01552cd8; } return i; }
extern "C" { Fc@* fn_00bb0b1c(const Lc@*, sz); void fn_00bb0aa8(Fc@*); extern const char @ST[]; extern void* g_01435074; extern void* g_014351b8; extern void* g_014351bc; }
@CLS
struct bc@ { bc@() throw(); virtual ~bc@() throw(); };
template <class F> static inline const F& uf@(const Lc@& c, Id@& id, const Fc@*& sv) {
  Lk@ l(0); const Fc@* ps = sv; sz i = id; const Fc@* pf = fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = ps; else if (F::cat(&ps) == (sz)-1) throw bc@(); else { pf = ps; sv = ps; ((Fc@*)pf)->inc(); fn_00bb0aa8((Fc@*)pf); }
  return *(const F*)pf;
}
struct Ib@ { virtual ~Ib@(); u32 sr; int st; u32 z[6]; Lc@* loc; void init() __asm__("fn_00baed40"); static void addstd(Ib@* t) __asm__("fn_00badcb0"); void clr(int s, bool r) __asm__("fn_00bae3b8"); Lc@ getl() const { return *loc; } int rdst() const { return st; } };
template <class E> struct Io@ : Ib@ { void* sb; void* tie; E fill; 
  void clear(int s, bool r = false) { Ib@::clr(sb == 0 ? s | 4 : s, r); }
  E widen(char c) const { const Ct@<E>& f = uf@<Ct@<E> >(getl(), @ID, @SV); return f.widen(c); }
  void init(void* b, bool std); };
template <class E> void Io@<E>::init(void* b, bool std) { Ib@::init(); sb = b; tie = 0; fill = widen(' '); if (sb == 0) CL; if (std) Ib@::addstd(this); else sr = 0; }
template void Io@<%s>::init(void*, bool);
'''%c
  t=t.replace('CL;','Ib@::clr(st | 4, false);')
  t=t.replace('@CLS','''struct Cv@ { void* a, *b, *c; }; 
struct Cb@ : Fc@ { Cb@(u32 n = 0) : Fc@(n) {} virtual ~Cb@() {} };
template <class E> struct Ct@ : Cb@ { void *a, *b, *c; u32 d; virtual int lo2(E*, const E*) const; virtual int lo(E) const; virtual int up2(E*, const E*) const; virtual int up(E) const; virtual E dw(char) const; 
  E widen(char ch) const { return dw(ch); }
  Ct@(sz n = 0) : Cb@(n) { Li@ i(@ST); init(i); } virtual ~Ct@(); void init(const Li@&) { @INI }
  static sz cat(const Fc@** p = 0) { if (p != 0 && *p == 0) *p = new Ct@<E>; return 2; } };''')
  return t.replace('@INI','b = g_014351b8; c = g_014351bc; a = g_01435074; d = 0;').replace('@ID','g_01552cc8').replace('@SV','g_01557128').replace('@ST','g_0122dc10').replace('@',x)
if __name__=='__main__':
  x,c,a,m='_01025564','char','01025564','c'; s='_ZN11Io%sI%sE4initEPvb'%(x,m); J=[(ios(x,c),'b')]
  r=run(a,s,J,['-O2']); print(a,[(q[0],J[q[2]][1]) for q in r],r[0][1][:900] if r[0][0]>9000 else ''); open(S+'/w60%s.cpp'%m,'w').write(J[r[0][2]][0])
