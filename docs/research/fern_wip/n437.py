import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
H=open('include/wkc2_xstring.h').read()
b=open(S+'/w52.cpp').read(); J=[(b.replace('#include "wkc2_xstring.h"',H),'b')]
import re
i=H.index('  Bs& appendx('); j=H.index('\n',i); L0=H[i:j]
def v(n,*ab):
  h=H; t=b
  for u,w in ab:
    if u=='X': h=h.replace(L0,w)
    elif u in h: h=h.replace(u,w)
    elif u in t: t=t.replace(u,w)
    else: print('no',n,u); return
  J.append((t.replace('#include "wkc2_xstring.h"',h),n))
P='  Bs& appendx(u32 n, E c) { if ((u32)-1 - m_n <= n) ((Xb*)this)->xlen(); '
v('sepk',('X',P+'if (0 < n) { u32 k = m_n + n; if (growi(k)) { chassign(m_n, n, c); eos(k); } } return *this; }'))
v('kfirst',('X',P+'u32 k = m_n + n; if (0 < n && growi(k)) { chassign(m_n, n, c); eos(k); } return *this; }'))
v('reuse',('X',P+'if (0 < n && growi(m_n + n)) { u32 k = m_n + n; chassign(m_n, n, c); eos(k); } return *this; }'))
v('cho',('X',P+'u32 k; if (0 < n && growi(k = m_n + n)) { u32 o = m_n; chassign(o, n, c); eos(k); } return *this; }'))
v('early',('X',P+'u32 k; if (n == 0 || !growi(k = m_n + n)) return *this; chassign(m_n, n, c); eos(k); return *this; }'))
v('chval',('void chassign(u32 off, u32 n, E c) { if (n == 1) as(*(my() + off), c); else T::set(my() + off, n, c); }','void chassign(u32 off, u32 n, E c) { if (n == 1) as(*(my() + off), c); else { E* q = my() + off; T::set(q, n, c); } }'))
v('setv',('static char* set(char* d, u32 n, char c) { return fn_00b9c180(d, c, n); }','static void set(char* d, u32 n, char c) { fn_00b9c180(d, c, n); }'))
v('setth',('extern "C" char* fn_00b9c180(char* d, int c, u32 n);','extern "C" char* fn_00b9c180(char* d, int c, u32 n) throw();'))
v('setvo',('extern "C" char* fn_00b9c180(char* d, int c, u32 n);','extern "C" void* fn_00b9c180(void* d, int c, __SIZE_TYPE__ n);'),('{ return fn_00b9c180(d, c, n); }','{ return (char*)fn_00b9c180(d, c, n); }'))
v('setb',('extern "C" char* fn_00b9c180(char* d, int c, u32 n);','extern "C" void* memset(void* d, int c, __SIZE_TYPE__ n) __asm__("fn_00b9c180");'),('{ return fn_00b9c180(d, c, n); }','{ return (char*)memset(d, c, n); }'))
v('cpyth',('extern "C" char* fn_00b90ec8(char* d, const char* s, u32 n);','extern "C" char* fn_00b90ec8(char* d, const char* s, u32 n) throw();'))
v('fwth',('u32 fn_00b90a28(const void*, u32, u32, void*);','u32 fn_00b90a28(const void*, u32, u32, void*) throw();'))
v('else',('if (n == 0) s.appendx(8, 0); break; }','if (n != 0) break; s.appendx(8, 0); break; }'))
s='_ZN11Fb_010264c0IcE4endwEv'
r=run('010264c0',s,J,['-O2']); print([(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in r]); open(S+'/w54.cpp','w').write(J[r[0][2]][0])
