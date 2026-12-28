import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n863 import *
hdr=open('include/wkc2_xstring.h').read()
def H(*p):
  def h(t):
    x=hdr
    for a,b in p: assert a in x,a; x=x.replace(a,b)
    return t.replace('#include "wkc2_xstring.h"',x)
  return h
MT=('extern "C" char* fn_00b9148c(char* d, const char* s, u32 n) throw();','extern "C" char* fn_00b9148c(char* d, const char* s, u32 n);')
MS=('extern "C" char* fn_00b9c180(char* d, int c, u32 n) throw();','extern "C" char* fn_00b9c180(char* d, int c, u32 n);')
i0="if (0 < n && grow(k = m_n + n)) { T::mov(my() + o + n, my() + o, m_n - o); chassign(o, n, c); eos(k); }"
E={'0':H(),'mt':H(MT),'ms':H(MS),'mts':H(MT,MS),
'rng':H((i0,"if (0 < n && grow(k = m_n + n)) { T::mov(my() + o + n, my() + o, m_n - o); chassign(o, n, c); eos(k); }\n    else ;")),
'mv2':H((i0,"if (0 < n && grow(k = m_n + n)) { E* d_ = my() + o + n; T::mov(d_, my() + o, m_n - o); chassign(o, n, c); eos(k); }")),
'mv3':H((i0,"if (0 < n && grow(k = m_n + n)) { E* d_ = my() + o; T::mov(d_ + n, d_, m_n - o); chassign(o, n, c); eos(k); }")),
'nk':H((i0,"if (0 < n) { k = m_n + n; if (grow(k)) { T::mov(my() + o + n, my() + o, m_n - o); chassign(o, n, c); eos(k); } }")),
}
if __name__=='__main__':
  J=[(fp(J0,0,V['psg'],E[e]),e) for e in E]
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
