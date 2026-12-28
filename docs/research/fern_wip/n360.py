import os,re,itertools; S=os.environ['S']; from kp import *
s=open(S+'/ty/00bb204c_094.cpp').read(); s=s[:s.index('Li_00bb204c* Li_00bb204c::ini()')]
T='p->m_c = 63; p->m_nm.assign("C"); g_01552cc0.cp = p; g_01552cc0.cp->inc(); new (&g_01552cc0.cl) Lc_00bb204c(g_01552cc0.cp);'
B={'a':'p = new Li_00bb204c; fn_00bb0bc8(p); '+T,'b':'fn_00bb0bc8(p = new Li_00bb204c); '+T,'c':'Li_00bb204c* q = new Li_00bb204c; p = q; fn_00bb0bc8(p); '+T,'d':'Li_00bb204c* q = new Li_00bb204c; fn_00bb0bc8(q); p = q; '+T,'e':'p = new Li_00bb204c(false); fn_00bb0bc8(p); '+T,'f':'p = mk(); fn_00bb0bc8(p); '+T,'g':'sg(p = new Li_00bb204c); '+T,'h':'sg(p = mk()); '+T,'i':'p = mk2(); sg(p); '+T,'j':'sg(p = new Li_00bb204c); st(p);','k':'p = new Li_00bb204c; sg(p); st(p);'}
pre='static inline Li_00bb204c* mk() { return new Li_00bb204c; } static inline Li_00bb204c* mk2() { Li_00bb204c* q = new Li_00bb204c; return q; } static inline void sg(Li_00bb204c* p) { fn_00bb0bc8(p); } static inline void st(Li_00bb204c* p) { '+T+' }\n'
O=['Li_00bb204c* p = (Li_00bb204c*)fn_00bc00b0(); if (p == 0) { Lk_00bb204c l(0); p = (Li_00bb204c*)fn_00bc00b0(); if (p == 0) { %s } } return p;',
'Li_00bb204c* p = (Li_00bb204c*)fn_00bc00b0(); if (p != 0) return p; { Lk_00bb204c l(0); p = (Li_00bb204c*)fn_00bc00b0(); if (p == 0) { %s } } return p;',
'Li_00bb204c* p = (Li_00bb204c*)fn_00bc00b0(); if (p == 0) { Lk_00bb204c l(0); p = (Li_00bb204c*)fn_00bc00b0(); if (p != 0) ; else { %s } } return p;']
N=['','void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");']
J=[]
for (b,bb),(o,oo),nw in itertools.product(B.items(),enumerate(O),(0,1,2)):
  t=s
  if nw==1: t=t.replace('void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");','extern "C" void* fn_00bb3234(__SIZE_TYPE__) throw(); inline void* operator new(__SIZE_TYPE__ n) throw() { return fn_00bb3234(n); }')
  if nw==2: t=t.replace('void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");','extern "C" u32 fn_00bb3234(__SIZE_TYPE__) throw(); inline void* operator new(__SIZE_TYPE__ n) throw() { return (void*)fn_00bb3234(n); }')
  J.append((t+pre+'Li_00bb204c* Li_00bb204c::ini() { '+oo%bb+' }\n',(b,o,nw)))
R=run('00bb204c','_ZN11Li_00bb204c3iniEv',J,['-O2']); print([(x[0],J[x[2]][1],x[1][:200] if x[0]>9000 else '') for x in R][:14]); open(S+'/w20.cpp','w').write(J[R[0][2]][0])
