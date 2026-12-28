import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n410b; from n410b import *
def ew(x,c,pre=''):
  t=full(x,c,'fn_x'); t=t[:t.index('template Fb%s<%s>::~Fb'%(x,c))]
  t=t.replace('#include "wkc2.h"',pre+'#include "wkc2_xstring.h"').replace('bool endw() __asm__("fn_x");','bool endw();').replace('extern "C" void* fn_00bb3234(__SIZE_TYPE__) throw();','extern "C" { void* fn_00bb3234(__SIZE_TYPE__) throw(); u32 fn_00b90a28(const void*, u32, u32, void*); }')
  t=t.replace('virtual void v4();','virtual int v4(int c = -1);').replace('void operator delete(void*) throw() __asm__("fn_00bada68");','')
  t=t.replace('enum Un'+x,'struct Cx@ { virtual ~Cx@(); virtual void c2(); virtual void c3(); virtual void c4(); virtual int c5(); virtual int c6(); virtual int unshift(Mb@&, char*, char*, char*&) const; int unsh(Mb@& s, char* a, char* b, char*& c) const { return unshift(s, a, b, c); } };\nenum Un@'.replace('@',x),1).replace('void* cvt;','Cx%s* cvt;'%x)
  t+='''struct Sx@ : Bs<char> { Sx@(u32 n, char c) { tidy(); assign(n, c); } Sx@& assign(u32 n, char c) { if (growi(n)) { chassign(0, n, c); eos(n); } return *this; } ~Sx@() { tidy(true); } char* bg() { return my(); } @X };
template <class E> bool Fb@<E>::endw() { if (cvt == 0 || !wr) return true;
  if (-1 == this->v4()) return false;
  Sx@ s(8, 0);
  for (;;) { char* d; switch (cvt->unsh(st, &*s.bg(), &*s.bg() + s.size(), d)) {
    case 0: wr = false;
    case 1: { u32 n = d - &*s.bg(); if (0 < n && n != fn_00b90a28(&*s.bg(), 1, n, fi)) return false; if (!wr) return true; if (n == 0) s.appendi(8, 0); break; }
    case 3: return true;
    default: return false; } } }
template bool Fb@<%s>::endw();
'''.replace('@X','').replace('@',x)%c
  return t
J=[(ew('_010264c0','char'),'b'),(ew('_010264c0','char','#define XS_TIDY_CALL\n'),'tc')]
for t,k in J[:]:
  J.append((t.replace('s.appendi(8, 0)','s.ap(8, 0)').replace('char* bg()','Sx_010264c0& ap(u32 n, char c) { if ((u32)-1 - m_n <= n) ((Xb*)this)->xlen(); u32 k; if (0 < n && growi(k = m_n + n)) { chassign(m_n, n, c); eos(k); } return *this; } char* bg()'),k+'g'))
if __name__=='__main__':
  s='_ZN11Fb_010264c0IcE4endwEv'; r=run('010264c0',s,J,['-O2']); print([(q[0],J[q[2]][1],q[1][:900] if q[0]>9000 else '') for q in r]); open(S+'/w51.cpp','w').write(J[r[0][2]][0])
