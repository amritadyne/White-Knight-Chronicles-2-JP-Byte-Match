import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *; import lh
O=['-O2']; a='00bb204c'; src=open(S+'/n209.py').read(); J=[]
exec('\n'.join(l for l in src.split('\n') if l.startswith(('LK=','B=','F='))))
DE='void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");'; assert DE in B
CL='struct Li_X : Fc_X {'
V=[('cls',B.replace(DE,'extern "C" void* fn_00bb3234(__SIZE_TYPE__) throw();').replace(CL,CL+' static void* operator new(__SIZE_TYPE__ n) throw() { return fn_00bb3234(n); } static void operator delete(void* p) { ::operator delete(p); }')),
('cls2',B.replace(DE,'').replace(CL,CL+' static void* operator new(__SIZE_TYPE__ n) throw() __asm__("fn_00bb3234"); static void operator delete(void* p) throw() __asm__("fn_00bada68");')),
('nothrow',B.replace(DE,'struct Nt {}; void* operator new(__SIZE_TYPE__, const Nt&) throw(); extern "C" void* fn_00bb3234(__SIZE_TYPE__) throw();')),
('u32',B.replace(DE,'extern "C" u32 fn_00bb3234(__SIZE_TYPE__) throw();').replace(CL,CL+' static void* operator new(__SIZE_TYPE__ n) throw() { return (void*)fn_00bb3234(n); } static void operator delete(void* p) { ::operator delete(p); }')),
('plain',B)]
for nm,b in V:
 for n in ('p = new Li_X; fn_00bb0bc8(p);','fn_00bb0bc8(p = new Li_X);','p = new Li_X(false); fn_00bb0bc8(p);','p = mk_X(); fn_00bb0bc8(p);','Li_X* q = new Li_X; p = q; fn_00bb0bc8(q);'):
  for th in (0,1):
    l=LK
    if th: l=l.replace('void fn_00b97664(int); void fn_00b975e8(int); void* fn_00bc00b0();','void fn_00b97664(int) throw(); void fn_00b975e8(int) throw(); void* fn_00bc00b0() throw();')
    for ff in (0,1):
     f=F if 'mk' not in n else 'static inline Li_X* mk_X() { return new Li_X; }\n'+F
     if ff: f=f.replace('p->m_nm @N','p->m_nm = "C"')
     y=lh.H('grow',1)+(l+b+f).replace('@S',n).replace('p->m_nm @N','p->m_nm.assign("C")').replace('m_r < (u32)-1','m_r != (u32)-1').replace('_X','_'+a)
     J.append((y,(nm,n,th,ff)))
sy='_Z10f_%sv'%a; R=run(a,sy,J,O); keep(a,sy,'u2',R,J); print([(r[0],J[r[2]][1]) for r in R][:10])
